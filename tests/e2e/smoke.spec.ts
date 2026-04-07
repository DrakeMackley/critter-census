import { test, expect } from '@playwright/test';

test('landing page loads and shows the map + title', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByRole('heading', { name: 'Critter Census' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Surprise me!' })).toBeVisible();
  await expect(page.locator('.maplibregl-canvas')).toBeVisible({ timeout: 10_000 });
});
