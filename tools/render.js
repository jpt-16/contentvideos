// usage: node tools/render.js <shot_id e.g. shot_01_hook> [--frames a,b,c] [--crf 18] [--keep]
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
(async () => {
  const root = path.resolve(__dirname, '..'); const id = process.argv[2];
  const fi = process.argv.indexOf('--frames'); const crfI = process.argv.indexOf('--crf');
  const crf = crfI > 0 ? process.argv[crfI + 1] : '18'; const only = fi > 0 ? process.argv[fi + 1].split(',').map(Number) : null;
  const dir = only ? path.join(root, 'build', 'preview') : path.join(root, 'build', id);
  fs.mkdirSync(dir, { recursive: true }); if (!only) for (const f of fs.readdirSync(dir)) fs.unlinkSync(path.join(dir, f));
  const mime = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
  const srv = http.createServer((q, r) => { const f = path.join(root, 'src', decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'Content-Type': mime[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); });
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
  const browser = await chromium.launch({ args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('PAGEERROR', e.message)); page.on('console', m => { if (m.type() === 'error') console.error('CONSOLE', m.text()); });
  await page.goto(`http://localhost:${port}/` + id + '.html'); await page.evaluate(() => document.fonts.ready); await page.waitForFunction(() => window.__frames);
  const n = await page.evaluate(() => window.__frames);
  const list = only || Array.from({ length: n }, (_, i) => i);
  for (const i of list) { await page.evaluate(i => window.renderFrame(i), i); await page.screenshot({ path: path.join(dir, only ? `${id}_${String(i).padStart(4, '0')}.png` : `frame_${String(i).padStart(4, '0')}.png`) }); }
  await browser.close(); srv.close();
  if (!only) {
    fs.mkdirSync(path.join(root, 'out'), { recursive: true });
    execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${dir}/frame_%04d.png -an -c:v libx264 -preset veryfast -crf ${crf} -pix_fmt yuv420p ${path.join(root, 'out', id + '.mp4')}`);
    console.log('done', id, n, 'frames');
  }
})();
