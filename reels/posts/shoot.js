// node posts/shoot.js posts/<folder>
// Every .s in slides.html becomes out/01.png, 02.png ... (1080x1350), with a check for content outside the margins.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2]);
  fs.mkdirSync(dir + '/out', { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + dir + '/slides.html');
  await p.evaluate(() => document.fonts.ready);
  const slides = await p.$$('.s');
  for (let i = 0; i < slides.length; i++) {
    const info = await slides[i].evaluate(e => {
      const r = e.getBoundingClientRect();
      const out = [...e.querySelectorAll('*')].filter(x => {
        const q = x.getBoundingClientRect();
        return q.left < r.left + 60 || q.right > r.right - 60 || q.bottom > r.bottom - 60;
      }).length;
      const a = e.querySelector('.r'), before = a && a.previousElementSibling;
      const gap = before ? Math.round(a.getBoundingClientRect().top - before.getBoundingClientRect().bottom) : 0;
      return `outside margins: ${out}, gap above the bottom part: ${gap}px`;
    });
    const name = String(i + 1).padStart(2, '0');
    console.log(name, info);
    await slides[i].screenshot({ path: `${dir}/out/${name}.png` });
  }
  await b.close();
})();
