import test from "node:test";
import assert from "node:assert/strict";
import { checkEndpoint, checkEndpoints, validateConfig } from "../src/checker.js";

test("marks a successful HTTP response as reachable", async () => {
  const result = await checkEndpoint(
    { name: "Local test", url: "https://example.test" },
    { fetchImpl: async () => ({ status: 200 }) }
  );
  assert.equal(result.reachable, true);
  assert.equal(result.status, 200);
  assert.equal(result.error, null);
});

test("marks an HTTP server error as unavailable", async () => {
  const result = await checkEndpoint(
    { name: "Server", url: "https://example.test" },
    { fetchImpl: async () => ({ status: 503 }) }
  );
  assert.equal(result.reachable, false);
  assert.equal(result.status, 503);
});

test("captures network failures without throwing", async () => {
  const result = await checkEndpoint(
    { name: "Offline", url: "https://example.test" },
    { fetchImpl: async () => { throw new Error("connection refused"); } }
  );
  assert.equal(result.reachable, false);
  assert.match(result.error, /connection refused/);
});

test("checks an endpoint list and preserves input order", async () => {
  const results = await checkEndpoints([
    { name: "First", url: "https://first.test" },
    { name: "Second", url: "https://second.test" },
  ], { fetchImpl: async () => ({ status: 204 }), concurrency: 2 });
  assert.deepEqual(results.map((item) => item.name), ["First", "Second"]);
});

test("rejects invalid endpoint configuration", () => {
  assert.throws(() => validateConfig({ endpoints: [{ name: "Bad", url: "file:///tmp/x" }] }), /HTTP or HTTPS/);
});
