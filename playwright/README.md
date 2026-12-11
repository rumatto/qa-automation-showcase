# Playwright browser check

The TypeScript test runs in headless Chromium against the synthetic inventory
fixture. It finds the heading and **Check availability** button by accessible
role, then checks that the status updates to **Field notebook · 3 in stock**.
[Test source](tests/inventory.spec.ts)

## Run with Docker

From the repository root, with Docker Compose installed:

```sh
docker compose build fixture playwright
docker compose run --rm playwright
docker compose down
```

Compose starts the fixture and sets `FIXTURE_URL`. The expected result is
**1 passed**. The Node dependencies are installed from the lockfile during
the image build.

## Reports

- HTML report at `artifacts/browser/playwright-report/index.html`
- JUnit XML at `artifacts/browser/junit.xml`

The workflow uploads both in **test-reports-playwright** under **Artifacts**
on the workflow run. The Playwright config also retains a screenshot and trace
when a test fails. [Workflow](../.github/workflows/check.yml)
