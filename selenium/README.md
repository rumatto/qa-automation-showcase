# Selenium and REST Assured checks

The Java 17 project runs browser and API tests through Maven and JUnit. Both
use the same synthetic inventory fixture.

| Test | Coverage |
| --- | --- |
| [Selenium WebDriver](src/test/java/showcase/InventoryBrowserTest.java) | Opens the inventory in Chromium, clicks **Check availability**, and waits for **Field notebook · 3 in stock** |
| [REST Assured](src/test/java/showcase/InventoryApiTest.java) | Checks the JSON returned for the notebook and the HTTP 404 response for an unknown item |

## Run with Docker

From the repository root, with Docker Compose installed:

```sh
docker compose build fixture selenium
docker compose run --rm selenium
docker compose down
```

Compose starts the fixture and the standalone Chromium WebDriver service.
It provides `FIXTURE_URL` and `SELENIUM_URL` to the Java runner. The expected
result is **3 passed**, one browser test and two API tests.

## Reports

Maven Surefire writes JUnit XML under `artifacts/selenium/` at the repository
root. GitHub Actions uploads these files in **test-reports-selenium** under
**Artifacts** on the workflow run. [Workflow](../.github/workflows/check.yml)
