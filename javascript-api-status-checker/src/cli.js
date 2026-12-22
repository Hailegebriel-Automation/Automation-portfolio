import { readFile, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import { checkEndpoints, validateConfig } from "./checker.js";

async function main() {
  const configPath = process.argv[2];
  if (!configPath) {
    console.error("Usage: node src/cli.js <config.json> [--json report.json]");
    process.exitCode = 2;
    return;
  }

  try {
    const config = validateConfig(JSON.parse(await readFile(configPath, "utf8")));
    const results = await checkEndpoints(config.endpoints, {
      timeoutMs: config.timeoutMs ?? 5000,
      concurrency: config.concurrency ?? 3,
    });

    console.log("\nAPI STATUS REPORT");
    console.log("=".repeat(72));
    for (const result of results) {
      const state = result.reachable ? "UP" : "DOWN";
      const status = result.status === null ? "no HTTP response" : `HTTP ${result.status}`;
      console.log(`${state.padEnd(5)}  ${result.name} — ${status} — ${result.responseTimeMs} ms`);
      if (result.error) console.log(`       ${result.error}`);
    }

    const jsonIndex = process.argv.indexOf("--json");
    if (jsonIndex !== -1 && process.argv[jsonIndex + 1]) {
      await writeFile(resolve(process.argv[jsonIndex + 1]), JSON.stringify({
        checkedAt: new Date().toISOString(),
        summary: {
          total: results.length,
          reachable: results.filter((item) => item.reachable).length,
          unavailable: results.filter((item) => !item.reachable).length,
        },
        results,
      }, null, 2) + "\n");
    }

    if (results.some((item) => !item.reachable)) process.exitCode = 1;
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exitCode = 2;
  }
}

main();
