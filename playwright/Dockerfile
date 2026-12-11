FROM mcr.microsoft.com/playwright:v1.60.0-noble

ENV CI=true

WORKDIR /workspace/playwright-typescript
COPY playwright/package*.json ./
RUN npm ci
COPY playwright/playwright.config.ts playwright/tsconfig.json ./
COPY playwright/pages ./pages
COPY playwright/tests ./tests
COPY playwright/utils ./utils

CMD ["npx", "playwright", "test"]
