const path = require('node:path');
const { pathToFileURL } = require('node:url');
const puppeteer = require('puppeteer');

const outputDir = path.resolve(__dirname, '../public/assets/labels');
const source = path.join(outputDir, '몬스멕타_오리지널_라벨_118x76mm.html');
const executablePath = process.env.CHROME_PATH || 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';

(async () => {
  const browser = await puppeteer.launch({
    executablePath,
    headless: true,
    args: ['--no-sandbox', '--disable-gpu'],
  });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 1400, height: 1100, deviceScaleFactor: 2 });
    await page.goto(pathToFileURL(source).href, { waitUntil: 'networkidle0' });
    await page.evaluate(() => document.fonts.ready);
    const measurements = await page.evaluate(() => {
      const result = {};
      for (const selector of ['.label', '.front', '.back', '.hero', '.core', '.facts', '.caution', '.makers', '.pet-note']) {
        const element = document.querySelector(selector);
        const rect = element.getBoundingClientRect();
        const parent = element.parentElement.getBoundingClientRect();
        result[selector] = {
          width: +(rect.width * 25.4 / 96).toFixed(2),
          height: +(rect.height * 25.4 / 96).toFixed(2),
          bottom: +((rect.bottom - parent.top) * 25.4 / 96).toFixed(2),
          scrollHeight: +(element.scrollHeight * 25.4 / 96).toFixed(2),
          overflow: element.scrollHeight > element.clientHeight + 1,
        };
      }
      return result;
    });
    console.log(JSON.stringify(measurements, null, 2));
    const label = await page.$('.label');
    await label.screenshot({ path: path.join(outputDir, '몬스멕타_오리지널_라벨_118x76mm_미리보기.png') });
    await page.setViewport({ width: 1400, height: 1100, deviceScaleFactor: 300 / 96 });
    await label.screenshot({ path: path.join(outputDir, '몬스멕타_오리지널_라벨_118x76mm_300dpi.png') });
    await page.pdf({
      path: path.join(outputDir, '몬스멕타_오리지널_라벨_118x76mm.pdf'),
      width: '118mm',
      height: '76mm',
      margin: { top: 0, right: 0, bottom: 0, left: 0 },
      printBackground: true,
      preferCSSPageSize: false,
    });
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
