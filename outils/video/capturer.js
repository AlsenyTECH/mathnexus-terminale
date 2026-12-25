// Capture tableau.html image par image (1920 × 1080).
//   node capturer.js plan.json sortie.mp4            → la vidéo (muette)
//   node capturer.js plan.json dossier --images 3,8  → des PNG aux instants donnés (contrôle de mise en page)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const plan = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const i = process.argv.indexOf('--images');
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: i > 0 ? 1 : 1.5 });
  p.on('pageerror', e => { console.error('ERREUR PAGE', e.message); process.exitCode = 1; });
  await p.goto('file://' + path.join(__dirname, 'tableau.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(s => charger(s), plan);
  if (i > 0) {
    const ts = process.argv[i + 1].split(',').map(Number);
    fs.mkdirSync(process.argv[3], { recursive: true });
    for (const t of ts) {
      await p.evaluate(t => rendre(t), t);
      await p.screenshot({ path: path.join(process.argv[3], 't' + String(t.toFixed(1)).padStart(6, '0') + '.png') });
    }
    await b.close(); return;
  }
  // Par morceaux de 1 200 images (1 min) : un morceau déjà fini n'est pas refait, puis on recolle.
  const n = Math.ceil(plan.total * plan.ips), M = 1200, dir = path.dirname(process.argv[3]);
  const e = 1.5 / plan.ips;
  const bouge = t => plan.actions.some(a => t >= a.debut - e && t <= a.debut + a.duree + e) || plan.beats.some(b => Math.abs(t - b.debut) <= e);
  const liste = [];
  for (let m0 = 0, q = 0; m0 < n; m0 += M, q++) {
    const f = path.join(dir, 'morceau-' + String(q).padStart(3, '0') + '.mp4');
    liste.push("file '" + f + "'");
    if (fs.existsSync(f)) continue;
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(plan.ips), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '27', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-r', String(plan.ips), '-f', 'mp4', f + '.part'],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    let img = null;
    for (let k = m0; k < Math.min(n, m0 + M); k++) {
      const t = k / plan.ips;   // rien ne bouge depuis l'image précédente : on la reprend telle quelle
      if (!img || bouge(t)) { await p.evaluate(t => rendre(t), t); img = await p.screenshot({ type: 'jpeg', quality: 90 }); }
      if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
    fs.renameSync(f + '.part', f);
    console.log('  image', Math.min(n, m0 + M), '/', n);
  }
  fs.writeFileSync(path.join(dir, 'liste.txt'), liste.join('\n') + '\n');
  await new Promise((ok, ko) => spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(dir, 'liste.txt'), '-c', 'copy', process.argv[3]],
    { stdio: 'inherit' }).on('close', c => c ? ko(new Error('concat')) : ok()));
  await b.close();
})();
