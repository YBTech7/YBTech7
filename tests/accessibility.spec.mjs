import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('home and project gallery pass WCAG A/AA automated rules', async ({page}) => {
  for (const route of ['index.html','showcase.html']) {
    await page.goto('/'+route);
    const results=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
    expect(results.violations.map(x=>({id:x.id,description:x.description,nodes:x.nodes.length}))).toEqual([]);
  }
});
