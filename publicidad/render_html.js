// Convierte cada .html de una carpeta en .jpg del tamaño del diseño: node render_html.js <carpeta-html> <carpeta-png>
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch(), p = await b.newPage({deviceScaleFactor: 1});
  for (const f of fs.readdirSync(src).filter(f => f.endsWith('.html')).sort()) {
    await p.goto('file://' + path.resolve(src, f), {waitUntil: 'networkidle'});
    await p.evaluate(() => document.fonts.ready);
    const el = await p.$('.c');
    await el.screenshot({path: path.join(out, f.replace(/\.html$/, '.jpg')), type: 'jpeg', quality: 90});
    console.log(f);
  }
  await b.close();
})();
