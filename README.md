# QA Automation Showcase

This monorepo demonstrates QA framework design, maintainability, reporting, and CI/CD patterns across three automation stacks.

## What problem this solves

Modern QA teams rarely work in one tool only. This repository shows how the same automation mindset can be applied across:

- Selenium WebDriver for browser-based regression coverage
- Java, Python, and TypeScript implementation styles
- UI and API automation patterns
- Reporting and CI publishing workflows

All scenarios run against bundled synthetic fixtures.

If you are reviewing this as a hiring manager or recruiter, the strongest end-to-end example is the Java framework:

- [Selenium Java framework README](selenium/README.md)
- [Public test summary](https://rumatto.github.io/qa-automation-showcase/report.html)

## Featured Example

### QA Automation Framework (Selenium + Java + JUnit 5)

This project demonstrates a scalable test automation framework using:

- Selenium WebDriver
- Java 17
- JUnit 5
- RestAssured
- Allure reporting
- Page Object Model (POM)

### Why this project?

Built to simulate a real-world QA automation setup used in production teams:

- reusable page objects instead of hard-coded selectors in tests
- separated UI and API suites for targeted execution
- config-driven runtime with environment overrides
- CI pipeline that runs all three suites and archives test reports
- failure diagnostics through screenshots and Allure artifacts

## Frameworks

| Framework | Stack | What it demonstrates | Docs | Allure report |
| --- | --- | --- | --- | --- |
| Playwright | TypeScript | modern web E2E + API testing, retry artifacts | [playwright-typescript/README.md](playwright/README.md) | [Allure](https://rumatto.github.io/qa-automation-showcase/reports/playwright/) |
| Selenium | Python | Python-based browser automation | [selenium-python/README.md](python/README.md) | [Allure](https://rumatto.github.io/qa-automation-showcase/reports/python/) |
| Selenium | Java | UI + API framework design, reporting, CI/CD | [selenium-java/README.md](selenium/README.md) | [Allure](https://rumatto.github.io/qa-automation-showcase/reports/selenium/) |

[Framework overview](https://rumatto.github.io/qa-automation-showcase/) · [Docker test report](https://rumatto.github.io/qa-automation-showcase/report.html) · [Main CI workflow](.github/workflows/check.yml)

## How to run

### Docker Compose

From the repository root, use Docker with the Compose plugin. The test runners
use local fixture containers for browser and API requests. The fixture containers
have no host port mappings. The build and Java runner download dependencies
from their package registries.

```bash
docker compose build
docker compose up -d --wait test-app test-api
docker compose run --rm playwright
docker compose run --rm selenium
docker compose run --rm python
docker compose down
```

Run the test commands individually to see each suite's exit status. The
Playwright suite includes a retry demo that deliberately fails its first
attempt and passes on retry.

The [main CI workflow](.github/workflows/check.yml) runs all three projects on
push and pull request, and is also available under **Run workflow**. Each project's
individual workflow can be started manually. [GitHub Actions runs](https://github.com/rumatto/qa-automation-showcase/actions/workflows/check.yml)

Docker writes run output to `artifacts/`. CI uploads a separate Allure HTML
report and raw results for each project. When all three jobs pass on `main`,
CI publishes the overview, Docker summary, and all three Allure reports from
that run to the root of the `gh-pages` branch. Each hosted Allure report
carries forward that project's history from the previous published report.

| Suite | Report | Results |
| --- | --- | --- |
| Playwright | `artifacts/playwright/playwright-report/index.html` | `artifacts/playwright/test-results/junit-results.xml` |
| Selenium Java | `artifacts/selenium-java/reports/tests/test/index.html` | `artifacts/selenium-java/test-results/test/` |
| Selenium Python | Allure inputs in `artifacts/selenium-python/allure-results/` | `artifacts/selenium-python/test-results/junit-results.xml` |

Playwright and Selenium Java also write Allure results under their respective
`artifacts/<suite>/allure-results/` directories. To view the HTML reports over
HTTP, run `python3 -m http.server 8765 --bind 127.0.0.1 --directory artifacts`
and open <http://127.0.0.1:8765/>.

Install and run native dependencies inside the relevant framework directory
when running without Docker.

### Selenium Java

```bash
cd selenium
./gradlew test
./gradlew uiTest
./gradlew apiTest
```

### Selenium Python

```bash
cd python
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

### Playwright TypeScript

```bash
cd playwright
npm ci
npx playwright install
npx playwright test
```

For the retry demo that fails once to generate screenshot, video, and retry trace artifacts:

```bash
cd playwright
npm run test:demo
```

## Recruiter Keywords

- Selenium WebDriver
- JUnit 5
- Test automation framework design
- Page Object Model
- API testing with RestAssured
- Allure reporting
- GitHub Actions CI/CD
- Regression test automation
