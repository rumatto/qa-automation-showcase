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

FROM maven:3.9.11-eclipse-temurin-17 AS rest-assured
WORKDIR /suite
COPY rest-assured/pom.xml ./
COPY rest-assured/src/ ./src/
RUN mvn -B -ntp -DskipTests test
CMD ["mvn", "-B", "-ntp", "test"]
