import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest


HEALTH_URL = f"{os.environ.get('FIXTURE_URL', 'http://127.0.0.1:8080')}/health"


def test_health_endpoint_reports_ready():
    with urlopen(HEALTH_URL, timeout=5) as response:
        assert response.status == 200
        assert response.headers.get_content_type() == "application/json"
        assert json.load(response) == {"status": "ready"}


def test_health_endpoint_rejects_post():
    request = Request(HEALTH_URL, method="POST")
    with pytest.raises(HTTPError) as error:
        urlopen(request, timeout=5).close()

    with error.value as response:
        assert response.code == 405
        assert json.load(response) == {"code": "method_not_allowed"}
