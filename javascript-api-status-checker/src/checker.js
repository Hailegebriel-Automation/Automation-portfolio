const DEFAULT_TIMEOUT_MS = 5000;

export async function checkEndpoint(endpoint, options = {}) {
  const fetchImpl = options.fetchImpl ?? fetch;
  const timeoutMs = options.timeoutMs ?? DEFAULT_TIMEOUT_MS;
  const startedAt = performance.now();
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const response = await fetchImpl(endpoint.url, {
      method: "GET",
      signal: controller.signal,
      headers: { accept: "application/json, text/plain, */*" },
    });
    const responseTimeMs = Math.round(performance.now() - startedAt);
    return {
      name: endpoint.name,
      url: endpoint.url,
      status: response.status,
      responseTimeMs,
      reachable: response.status >= 200 && response.status < 400,
      error: null,
    };
  } catch (error) {
    const responseTimeMs = Math.round(performance.now() - startedAt);
    const timedOut = error?.name === "AbortError";
    return {
      name: endpoint.name,
      url: endpoint.url,
      status: null,
      responseTimeMs,
      reachable: false,
      error: timedOut ? `Timed out after ${timeoutMs} ms` : (error?.message || "Network request failed"),
    };
  } finally {
    clearTimeout(timeout);
  }
}

export async function checkEndpoints(endpoints, options = {}) {
  const concurrency = Math.max(1, Math.floor(options.concurrency ?? 3));
  const results = new Array(endpoints.length);
  let nextIndex = 0;

  async function worker() {
    while (true) {
      const index = nextIndex++;
      if (index >= endpoints.length) return;
      results[index] = await checkEndpoint(endpoints[index], options);
    }
  }

  await Promise.all(
    Array.from({ length: Math.min(concurrency, endpoints.length) }, () => worker())
  );
  return results;
}

export function validateConfig(config) {
  if (!config || !Array.isArray(config.endpoints)) {
    throw new Error("Configuration must contain an endpoints array.");
  }
  if (config.endpoints.length === 0) {
    throw new Error("Add at least one endpoint to check.");
  }
  for (const [index, endpoint] of config.endpoints.entries()) {
    if (!endpoint?.name || !endpoint?.url) {
      throw new Error(`Endpoint ${index + 1} requires a name and URL.`);
    }
    let parsed;
    try {
      parsed = new URL(endpoint.url);
    } catch {
      throw new Error(`Endpoint ${index + 1} has an invalid URL.`);
    }
    if (!["http:", "https:"].includes(parsed.protocol)) {
      throw new Error(`Endpoint ${index + 1} must use HTTP or HTTPS.`);
    }
  }
  return config;
}
