// Optional real-browser coverage for FR-013. Requires Playwright and a browser.
// Start tests/test_reading_mode.py --serve first. Run with node; set
// READING_TEST_URL (default http://127.0.0.1:18763) and optionally
// READING_BROWSER_PATH to an existing Chromium executable.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({
    headless: true,
    ...(process.env.READING_BROWSER_PATH ? { executablePath: process.env.READING_BROWSER_PATH } : {})
  });
  try {
    const base = process.env.READING_TEST_URL || 'http://127.0.0.1:18763';
    const url = base + '/functional-requirements/FR-001-reading';
    const first = await browser.newContext();
    const second = await browser.newContext();
    const page = await first.newPage();
    const other = await second.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(url);
    await other.goto(url);
    const article = page.locator('.detail-pane');
    const original = await article.innerText();
    assert.match(original, /GLO-001/);
    assert.equal(await page.locator('.detail-head').isVisible(), true);

    async function toggle(target) {
      await target.locator('#menu > summary').click();
      await target.locator('#reading-mode-toggle').click();
      await target.locator('#menu > summary').click();
    }
    await toggle(page);
    assert.equal(await page.locator('#reading-mode-toggle').getAttribute('aria-checked'), 'true');
    const clean = await article.innerText();
    assert.match(clean, /As a customer I read Customer & account holder/);
    assert.match(clean, /missing term/);
    assert.match(clean, /user story format/);
    assert.match(clean, /Account "owner" <review>/);
    assert.match(clean, /Unresolved reference/);
    assert.match(clean, /ISO-25010 and SKU-123/);
    assert.match(clean, /Keep the criterion visible/);
    assert.match(clean, /Business rules/);
    assert.doesNotMatch(clean, /Hierarchy|Technical details|Hidden with/);
    // Literal code examples are content and retain their IDs.
    const prose = await article.evaluate(el => {
      const copy = el.cloneNode(true);
      copy.querySelectorAll('pre, code, .reading-full, .reading-metadata').forEach(n => n.remove());
      return copy.textContent;
    });
    assert.doesNotMatch(prose, /GLO-001|FR-999|\[\[/);
    assert.match(await article.locator('pre').innerText(), /GLO-001/);
    assert.equal(await article.locator('a.wl').first().isVisible(), false);
    assert.equal(await page.locator('.detail-head').isVisible(), false);
    assert.equal(await page.locator('.provenance').isVisible(), false);
    assert.equal(await page.locator('.mainnav').isVisible(), true);

    await page.goto(base + '/functional-requirements/FR-002-feature');
    await page.locator('.goals-diagram svg').waitFor({ state: 'visible' });
    assert.equal(await page.locator('.fr-breakdown').isVisible(), false);
    await toggle(page);
    assert.equal(await page.locator('.fr-breakdown').isVisible(), true);
    await toggle(page);
    await page.goto(url);

    // Persistence after reload, a later visit and an additional tab.
    await page.reload();
    assert.equal(await page.locator('.detail-head').isVisible(), false);
    await page.goto(base + '/help');
    await page.goto(url);
    assert.equal(await page.locator('.detail-head').isVisible(), false);
    const later = await first.newPage();
    await later.goto(url);
    assert.equal(await later.locator('.detail-head').isVisible(), false);

    // Another viewer at exactly the same origin has independent storage.
    assert.equal(await other.locator('.detail-head').isVisible(), true);
    assert.equal(await other.locator('#reading-mode-toggle').getAttribute('aria-checked'), 'false');
    await other.reload();
    assert.equal(await other.locator('.detail-head').isVisible(), true);

    await toggle(page);
    assert.equal(await article.innerText(), original);
    assert.equal(await page.locator('.detail-head').isVisible(), true);
    await later.waitForFunction(() => !document.documentElement.hasAttribute('data-reading-mode'));

    // Storage can be unavailable without breaking the current-page control.
    const blocked = await browser.newContext({ viewport: { width: 390, height: 844 } });
    await blocked.addInitScript(() => {
      Storage.prototype.getItem = () => { throw new Error('Storage blocked'); };
      Storage.prototype.setItem = () => { throw new Error('Storage blocked'); };
    });
    const mobile = await blocked.newPage();
    mobile.on('pageerror', error => errors.push(error.message));
    await mobile.goto(url);
    await toggle(mobile);
    assert.equal(await mobile.locator('.detail-head').isVisible(), false);
    assert.equal(await mobile.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await toggle(mobile);
    assert.equal(await mobile.locator('.detail-head').isVisible(), true);
    assert.deepEqual(errors, []);
    console.log('OK: FR-013 browser criteria (plain wording, persistence, independent viewers, restoration, blocked storage, mobile width)');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
