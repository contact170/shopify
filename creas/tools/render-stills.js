// Rendu des visuels statiques : node render-stills.js <sortie> <fichier.html>... [--formats 45,916]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
(async () => {
  const args = process.argv.slice(2);
  let formats = ['45', '916'];
  const fi = args.indexOf('--formats'); if (fi >= 0) { formats = args[fi + 1].split(','); args.splice(fi, 2); }
  const out = args.shift(); fs.mkdirSync(out, { recursive: true });
  const dims = { '45': [1080, 1350], '916': [1080, 1920], '11': [1080, 1080], '169': [1920, 1080], 'yt': [1280, 720] };
  const b = await chromium.launch();
  for (const f of args) {
    for (const fmt of formats) {
      const [w, h] = dims[fmt];
      const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      await p.goto('file://' + path.resolve(f) + '?f=' + fmt);
      await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))); });
      await p.waitForTimeout(150);
      const base = path.basename(f, '.html');
      const tmp = path.join(out, `${base}_${fmt}@2x.png`);
      await p.screenshot({ path: tmp });
      const fin = path.join(out, `${base}_${fmt === '45' ? '1080x1350' : fmt === '916' ? '1080x1920' : fmt === 'yt' ? '1280x720' : w + 'x' + h}.png`);
      execFileSync('python3', ['-c', `from PIL import Image\nim=Image.open(${JSON.stringify(tmp)}).convert('RGB')\nim.resize((${w},${h}),Image.LANCZOS).save(${JSON.stringify(fin)},optimize=True)`]);
      fs.unlinkSync(tmp);
      console.log('✓', fin);
      await p.close();
    }
  }
  await b.close();
})();
