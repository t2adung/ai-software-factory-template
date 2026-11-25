import { performance } from 'node:perf_hooks';
import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const quiz = 'http://127.0.0.1:5173';
const pricing = 'http://127.0.0.1:5174';

test('quiz supports keyboard grading and retry on a small screen @browser', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.goto(quiz);
  await expect(page.getByText('Which number is prime?')).toBeVisible();
  await page.keyboard.press('Tab');
  await expect(page.getByRole('radio', { name: '4' })).toBeFocused();
  await page.keyboard.press('Space');
  await page.keyboard.press('Tab');
  await page.keyboard.press('Enter');
  await expect(page.getByRole('status')).toHaveText('Try another answer.');
  await page.getByRole('radio', { name: '7' }).check();
  await page.getByRole('button', { name: 'Check answer' }).click();
  await expect(page.getByRole('status')).toHaveText('Correct!');
});

test('pricing calculates a quote and reports request failure @browser', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.goto(pricing);
  await page.getByLabel('Team seats').fill('10');
  await page.getByRole('button', { name: 'Calculate price' }).click();
  await expect(page.getByRole('status')).toHaveText('$90.00 per month');
  await page.route('**/api/quote?*', (route) => route.abort());
  await page.getByRole('button', { name: 'Calculate price' }).click();
  await expect(page.getByRole('status')).toContainText('Try again.');
});

for (const [name, url] of [['quiz', quiz], ['pricing', pricing]]) {
  test(name + ' fits small and desktop viewports @responsive', async ({ page }) => {
    await page.goto(url);
    for (const width of [320, 1280]) {
      await page.setViewportSize({ width, height: 720 });
      await expect(page.getByRole('button')).toBeVisible();
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(width);
    }
  });

  test(name + ' has no axe WCAG A/AA findings @accessibility', async ({ page }) => {
    await page.goto(url);
    await expect(page.getByRole('button')).toBeVisible();
    const results = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
      .analyze();
    expect(results.violations).toEqual([]);
  });
}

test('reference APIs meet the local smoke budget @performance', async ({ request }) => {
  for (const url of [quiz + '/api/quiz', pricing + '/api/quote?seats=10']) {
    const samples = [];
    for (let index = 0; index < 10; index++) {
      const start = performance.now();
      const response = await request.get(url);
      expect(response.ok()).toBe(true);
      await response.body();
      samples.push(performance.now() - start);
    }
    samples.sort((a, b) => a - b);
    expect(samples[9], url).toBeLessThan(1000);
  }
});
