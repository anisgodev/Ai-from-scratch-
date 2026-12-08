// Renders a module's HTML to a print-ready A4 PDF with page numbers.
// Usage: node build/build-pdf.js modules/01-what-is-ai/module-01.html dist/Module-01-What-is-AI.pdf
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [src, out] = process.argv.slice(2);
  if (!src || !out) { console.error('usage: build-pdf.js <input.html> <output.pdf>'); process.exit(1); }
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const title = await page.title();
  // The cover (page 1) is printed without a footer, the rest with page numbers; then merged.
  const os = require('os'), fs = require('fs'), { execFileSync } = require('child_process');
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'aifs-'));
  const cover = path.join(tmp, 'cover.pdf'), body = path.join(tmp, 'body.pdf');
  await page.pdf({ path: cover, format: 'A4', printBackground: true, preferCSSPageSize: true, pageRanges: '1' });
  await page.pdf({
    path: body,
    pageRanges: '2-',
    format: 'A4',
    printBackground: true,
    preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: `<div style="font-family:Inter,sans-serif;font-size:8px;color:#8a93a3;width:100%;padding:0 18mm;display:flex;justify-content:space-between;">
      <span>${title.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</span><span class="pageNumber"></span></div>`,
  });
  await browser.close();
  execFileSync('pdfunite', [cover, body, out]);
  console.log('wrote', out);
})();
