# QA Automation Showcase

A small browser and API test suite for a synthetic stationery inventory. Playwright
with TypeScript checks the stock count a user sees. REST Assured with JUnit checks
the JSON response and the error returned for an unknown item. Both suites use the
same local fixture on the Docker Compose network.

## Docker quick start

Use Docker with the Compose plugin. From the repository root, run these commands
in order. The build and Java test runner fetch dependencies from public package
registries.

```sh
docker compose build
docker compose up -d --wait fixture
docker compose run --rm playwright
docker compose run --rm rest-assured
docker compose down
```

Each runner returns its own test exit status. The fixture uses no published host
port. GitHub Actions runs the same commands and uploads the reports as an artifact.

## Reports

- [Sample report from a Docker run](docs/index.html)
- Playwright HTML report at `artifacts/browser/playwright-report/index.html`
- Playwright JUnit XML at `artifacts/browser/junit.xml`
- REST Assured JUnit XML under `artifacts/api/`

With Python 3 installed, serve the detailed reports locally using
`python3 -m http.server 8765 --bind 127.0.0.1 --directory artifacts`, then open
<http://127.0.0.1:8765/browser/playwright-report/>.

Regenerate the sample page from the two local JUnit reports by running
`python3 tools/render_report.py` from the repository root.
