# API Status Checker

A lightweight Node.js command-line utility that checks a list of HTTP endpoints and reports availability, response status, and response time.

## Features

- Reads endpoint URLs from a JSON configuration file.
- Checks endpoints concurrently with a configurable timeout.
- Measures response time with a monotonic clock.
- Distinguishes HTTP errors, network failures, and timeouts.
- Emits readable terminal output and a machine-readable JSON report.
- Includes automated tests with Node's built-in test runner.

## Requirements

- Node.js 18+ (uses the built-in Fetch API)
- No third-party dependencies

## Run

```bash
node src/cli.js config/endpoints.json
```

Optional JSON output:

```bash
node src/cli.js config/endpoints.json --json report.json
```

## Configuration

```json
{
  "timeoutMs": 5000,
  "concurrency": 3,
  "endpoints": [
    { "name": "Example", "url": "https://example.com" }
  ]
}
```

## Test

```bash
npm test
```

## Notes

This utility performs HTTP checks only; it does not authenticate, modify remote systems, or guarantee application-level correctness. A 2xx or 3xx response is considered reachable. Keep endpoint lists limited to systems you are authorized to monitor.
