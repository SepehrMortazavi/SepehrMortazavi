// Renders jozveh.html to an A4 PDF with page numbers.  Run:  node make_pdf.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'jozveh.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: path.join(__dirname, 'Jozveh-Data-Ecosystems.pdf'), format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#667">' +
      '<span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: { top: '15mm', bottom: '17mm', left: '14mm', right: '14mm' },
  });
  await browser.close();
  console.log('wrote Jozveh-Data-Ecosystems.pdf');
})();
