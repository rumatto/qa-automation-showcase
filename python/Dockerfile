FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER=/usr/bin/chromedriver

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY python/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY python/pytest.ini ./
COPY python/pages ./pages
COPY python/tests ./tests
COPY python/utils ./utils

CMD ["pytest", "-q", "--junitxml=test-results/junit-results.xml", "--alluredir=allure-results", "--clean-alluredir"]
