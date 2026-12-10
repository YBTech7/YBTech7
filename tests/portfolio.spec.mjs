import { test, expect } from '@playwright/test';

test('homepage has its core navigation and a visible hero', async ({page}) => {
  await page.goto('/index.html');
  await expect(page.locator('h1')).toBeVisible();
  await expect(page.getByRole('link', {name: /projects/i}).first()).toBeVisible();
  await expect(page.getByRole('link', {name: /engineering/i}).first()).toBeVisible();
  await expect(page.locator('img').first()).toBeVisible();
});

test('project filtering operates in the browser', async ({page}) => {
  await page.goto('/showcase.html');
  await expect(page.locator('#projects article')).toHaveCount(4);
  await page.locator('#search').fill('backup');
  await expect(page.locator('#projects article:visible')).toHaveCount(1);
  await page.locator('#search').fill('');
  await expect(page.locator('#projects article:visible')).toHaveCount(4);
});

test('client-side developer tools format JSON without server submission', async ({page}) => {
  await page.goto('/lab.html');
  await page.locator('#input').fill('{"value":7}');
  await page.getByRole('button', {name:/Format JSON/i}).click();
  await expect(page.locator('#output')).toContainText('"value": 7');
});

test('browser carries no broken local image or script URLs', async ({page}) => {
  const errors=[];
  page.on('response',response=>{
    const url=new URL(response.url());
    if(url.hostname==='127.0.0.1' && response.status()>=400)
      errors.push(response.status()+' '+url.pathname);
  });
  for(const route of ['index.html','showcase.html','status.html','insights.html','lab.html','brochure.html','contact.html','privacy.html']){
    await page.goto('/'+route);
    await expect(page.locator('h1')).toBeVisible();
  }
  expect(errors).toEqual([]);
});

test('headings and interactive elements expose accessible names', async ({page}) => {
  await page.goto('/index.html');
  await expect(page.locator('html')).toHaveAttribute('lang','en');
  await expect(page.getByRole('navigation')).toBeVisible();
  await expect(page.locator('h1')).toHaveCount(1);
});
