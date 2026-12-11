# Selenium (Python)

Small Selenium + Python example framework with:

- `pytest` as the runner
- Page objects in `pages/`
- Shared fixtures in `tests/conftest.py`
- Failure screenshots in `test-results/`
- A bundled demo app with optional `BASE_URL` override

## Report links

- Public Docker summary: <https://rumatto.github.io/qa-automation-showcase/report.html>
- [Individual Allure report](https://rumatto.github.io/qa-automation-showcase/reports/python/)

## Docker Compose

Run from the repository root:

```sh
docker compose build --with-dependencies python
docker compose run --rm python
docker compose down
```

Compose starts the bundled fixtures and routes the suite to them on its
internal network. Hosted runs retain this project's results in the
`test-reports-python` artifact. [Individual workflow](../.github/workflows/selenium-python.yml)

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Common commands

```bash
pytest
pytest tests/test_login.py
BASE_URL=http://127.0.0.1:3000/app.html pytest
```

## How it is organized

- `tests/`: pytest suites for login, navigation, and form flows
- `pages/`: page objects used by the tests
- `tests/conftest.py`: shared driver lifecycle, page fixtures, and failure screenshots
- `utils/test_app.py`: shared demo credentials
- `utils/app_paths.py`: app URL resolution with local fallback

## Environment behavior

This project can run with no environment variables. If `BASE_URL` is not provided, it serves the bundled demo app from `tests/app.html` over localhost.

If you want to point the suite at another app instance, set `BASE_URL` to the page entry URL before running `pytest`.

## Reports and artifacts

From Docker, JUnit XML is at `artifacts/selenium-python/test-results/junit-results.xml` and Allure inputs are under `artifacts/selenium-python/allure-results/`. After a failed run, pytest saves screenshots under `test-results/`.
