// node png.js OUTDIR : render every .svg in OUTDIR to a .png beside it (2x), with the preinstalled Chromium.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = process.argv[2]; const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const s = fs.readFileSync(path.join(dir, f), 'utf8');
    const m = s.match(/viewBox="0 0 (\d+) (\d+)"/); const w = +m[1], h = +m[2];
    await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<html><body style="margin:0">${s.replace(/width="[^"]*" height="[^"]*" viewBox/, `width="${w}" height="${h}" viewBox`)}</body></html>`);
    await p.screenshot({ path: path.join(dir, f.replace('.svg', '.png')), clip: { x: 0, y: 0, width: w, height: h } });
  }
  await b.close();
})();
