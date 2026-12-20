// Miniatures YouTube 1280×720 : node render-miniatures.js <sortie>
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const noms = ['V01-offre-noel','V02-zero-abonnement','V03-installation-30-min','V04-securite-integrale','V05-configurateur','V06-paiement-alma','V07-une-seule-appli','V08-coupure','V09-dissuasion','V10-pourquoi-daewoo'];
(async () => {
  const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (let n = 1; n <= 10; n++) {
    const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.resolve(__dirname, '../youtube/miniatures.html') + '?n=' + n);
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => 0))); });
    await p.waitForFunction(() => document.body.dataset.pret);
    const tmp = path.join(out, 'tmp@2x.png'), fin = path.join(out, noms[n - 1] + '_miniature_1280x720.jpg');
    await p.screenshot({ path: tmp });
    execFileSync('python3', ['-c', `from PIL import Image\nImage.open(${JSON.stringify(tmp)}).convert('RGB').resize((1280,720),Image.LANCZOS).save(${JSON.stringify(fin)},quality=92)`]);
    fs.unlinkSync(tmp); console.log('✓', fin); await p.close();
  }
  await b.close();
})();
