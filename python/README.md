# Python API checks

Python 3.12 and pytest exercise the HTTP interface of the shared synthetic
inventory service. [Test source](tests/test_fixture_health.py)

| Request | Expected response |
| --- | --- |
| `GET /health` | HTTP 200, JSON content type, and `{"status": "ready"}` |
| `POST /health` | HTTP 405 and `{"code": "method_not_allowed"}` |

## Run with Docker

From the repository root, with Docker Compose installed:

```sh
docker compose build fixture python
docker compose run --rm python
docker compose down
```

Compose starts the fixture on its internal network and sets `FIXTURE_URL`
for the pytest runner. The expected result is **2 passed**.

## Reports

The runner saves JUnit XML to `artifacts/python/junit.xml` at the repository
root. GitHub Actions uploads it in **test-reports-python** under **Artifacts**
on the workflow run. [Workflow](../.github/workflows/check.yml)
