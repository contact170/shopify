// Rendu vidéo déterministe : node render-video.js page.html sortie.mp4 [--fps 30] [--stills 1.5,4,9 --out dossier] [--de s --a s]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { spawn } = require('child_process');
(async () => {
  const args = process.argv.slice(2), opt = {};
  for (let i = 0; i < args.length; i++) if (args[i].startsWith('--')) { opt[args[i].slice(2)] = args[i + 1]; args.splice(i, 2); i--; }
  const [page, sortie] = args, fps = +(opt.fps || 30);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: +(opt.dsf || 1) });
  await p.goto('file://' + path.resolve(page) + '?f=169');
  await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => 0))); });
  const dur = await p.evaluate(() => motionInit());
  if (opt.stills) {
    fs.mkdirSync(opt.out, { recursive: true });
    for (const t of opt.stills.split(',').map(Number)) {
      await p.evaluate(t => seek(t), t);
      const f = path.join(opt.out, path.basename(page, '.html') + '_' + t.toFixed(2).padStart(6, '0') + '.png');
      await p.screenshot({ path: f }); console.log('✓', f);
    }
    await b.close(); return;
  }
  const de = +(opt.de || 0), a = +(opt.a || dur), n = Math.round((a - de) * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000',
    '-map', '0:v', '-map', '1:a', '-shortest', '-c:v', 'libx264', '-preset', opt.preset || 'slow', '-crf', opt.crf || '18', '-pix_fmt', 'yuv420p',
    '-profile:v', 'high', '-tune', 'animation', '-g', String(fps * 2), '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', sortie], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => seek(t), de + i / fps);
    const buf = await p.screenshot({ type: 'png' });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`${path.basename(page)} ${i}/${n} (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  console.log('✓', sortie, n, 'images en', ((Date.now() - t0) / 1000).toFixed(0), 's');
  await b.close();
})();
