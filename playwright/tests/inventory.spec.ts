import { expect, test } from '@playwright/test';

test('shows the stock count after checking availability', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByRole('heading', { name: 'Stationery inventory' })).toBeVisible();
  await page.getByRole('button', { name: 'Check availability' }).click();
  await expect(page.getByRole('status')).toHaveText('Field notebook · 3 in stock');
});
