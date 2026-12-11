# QA Automation Showcase

Three test projects share a synthetic stationery inventory on the Docker Compose
network. The tests were written for this showcase and exercise only that fixture.

| Project | Stack | Coverage |
| --- | --- | --- |
| [Python](python/README.md) | Python and pytest | Fixture readiness, JSON response, and HTTP method handling |
| [Selenium](selenium/README.md) | Java, Selenium WebDriver, JUnit, and REST Assured | Browser stock check and inventory API contract |
| [Playwright](playwright/README.md) | TypeScript and Playwright | Browser stock check through accessible roles |

## Docker quick start

Run these commands from the repository root with Docker Compose. The build and
Java runner fetch dependencies from public package registries.

```sh
docker compose build
docker compose up -d --wait fixture selenium-browser
docker compose run --rm python
docker compose run --rm selenium
docker compose run --rm playwright
docker compose down
```

You can run one project at a time by building the fixture and selected project,
then running its service. Compose starts and waits for its dependencies.
Each project returns its own exit status. The fixture and Selenium browser run
on the Compose network without published host ports. GitHub Actions runs the
three projects independently and uploads a report artifact for each.

## Reports

- [Sample report from a Docker run](docs/index.html)
- Python JUnit XML at `artifacts/python/junit.xml`
- Selenium and REST Assured JUnit XML under `artifacts/selenium/`
- Playwright HTML at `artifacts/browser/playwright-report/index.html`
- Playwright JUnit XML at `artifacts/browser/junit.xml`

With Python 3 installed, serve the detailed reports locally using
`python3 -m http.server 8765 --bind 127.0.0.1 --directory artifacts`, then open
<http://127.0.0.1:8765/browser/playwright-report/>.

Regenerate the sample page from all three projects' JUnit reports by running
`python3 tools/render_report.py` from the repository root.
