import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  forbidOnly: true,
  workers: 1,
  outputDir: 'results/test-results',
  reporter: [
    ['line'],
    ['junit', { outputFile: 'results/junit.xml' }],
    ['html', { outputFolder: 'results/playwright-report', open: 'never' }],
  ],
  use: {
    baseURL: process.env.FIXTURE_URL ?? 'http://127.0.0.1:8080',
    browserName: 'chromium',
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },
});
