# Playwright (TypeScript)

Small Playwright + TypeScript example framework with:

- Playwright Test as the runner
- Page objects in `pages/`
- Shared fixtures in `utils/fixtures.ts`
- API tests using Playwright request contexts
- HTML, JUnit, and Allure reporting
- Screenshots, trace, and video for failed or retried runs

## Report links

- Public Docker summary: <https://rumatto.github.io/qa-automation-showcase/report.html>
- [Individual Allure report](https://rumatto.github.io/qa-automation-showcase/reports/playwright/)

## Docker Compose

Run from the repository root:

```sh
docker compose build --with-dependencies playwright
docker compose run --rm playwright
docker compose down
```

Compose starts the bundled fixtures and routes the suite to them on its
internal network. Hosted runs retain this project's results in the
`test-reports-playwright` artifact. [Individual workflow](../.github/workflows/playwright-typescript.yml)

## Setup

```bash
npm ci
npx playwright install
```

## Common commands

```bash
npm test
npm run test:headed
npm run test:ui
npm run test:dev
npm run test:demo
```

`npm test` runs with `TEST_ENV=testing` by default.

API examples live in `tests/api.spec.ts`. They use `API_BASE_URL` if provided; otherwise they start a bundled local demo API server automatically.

## Retry demo for artifacts

This framework includes a dedicated retry example in `tests/demo-rerun.spec.ts`.

How to find the test case:

- file: `playwright/tests/demo-rerun.spec.ts`
- suite: `Demo retry flow`
- test: `fails once for artifacts and passes on rerun`

The demo test is designed to fail on the first attempt and pass on the retry so the report contains the most useful failure artifacts:

- failure screenshot from the first attempt
- retained video for the failed attempt
- trace captured on the first retry

Run it with:

```bash
npm run test:demo
```

Or run the single test directly:

```bash
npx playwright test tests/demo-rerun.spec.ts --grep "fails once for artifacts and passes on rerun"
```

The behavior is driven by `playwright.config.ts`:

- `retries: process.env.CI ? 1 : 0`
- `trace: 'on-first-retry'`
- `screenshot: 'only-on-failure'`
- `video: 'retain-on-failure'`

Inside the demo test, `testInfo.retry === 0` is used to force the first run to fail intentionally. That creates the screenshot and video artifacts before the rerun succeeds.

## How it is organized

- `tests/`: Playwright specs for login, navigation, and form flows
- `pages/`: page objects used by the tests
- `utils/fixtures.ts`: shared `test` object that wires page objects into each test
- `utils/testApiServer.ts`: local demo API used by the request-based API tests
- `utils/env.ts`: optional `.env.<TEST_ENV>` loading
- `utils/globalSetup.ts`: early environment validation hook
- `playwright.config.ts`: retries, workers, reporters, and artifact settings

## Environment behavior

This project can run with no `.env` file. If `BASE_URL` is not provided, it falls back to the bundled demo app.

If you want environment-specific config, create files like:

```bash
.env.testing
.env.dev
.env.demo
```

and run the matching script, for example:

```bash
npm run test:dev
```

## Reports and artifacts

From Docker, outputs are under `artifacts/playwright/`. After a run, Playwright produces:

- `playwright-report/index.html`
- `test-results/junit-results.xml`
- `allure-results/` for Allure
- screenshots for failed attempts
- video for failed attempts when retention rules keep it
- trace data on the first retry

To open the Allure report:

```bash
npm run allure:generate
npm run allure:open
```
