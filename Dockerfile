FROM node:24-alpine AS fixture
WORKDIR /fixture
COPY fixture/ ./
USER node
CMD ["node", "server.cjs"]

FROM mcr.microsoft.com/playwright:v1.60.0-noble AS playwright
WORKDIR /suite
COPY playwright/package.json playwright/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY playwright/playwright.config.ts ./
COPY playwright/tests/ ./tests/
CMD ["npm", "test"]

FROM maven:3.9.11-eclipse-temurin-17 AS selenium
WORKDIR /suite
COPY selenium/pom.xml ./
COPY selenium/src/ ./src/
RUN mvn -B -ntp -DskipTests test
CMD ["mvn", "-B", "-ntp", "test"]

FROM python:3.12-slim-bookworm AS python
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /suite
COPY python/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY python/tests/ ./tests/
CMD ["python", "-m", "pytest", "-q", "--junitxml=results/junit.xml"]
