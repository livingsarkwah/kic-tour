# builds the self-contained website from web/
import os,shutil,json,hashlib,re,subprocess
from pathlib import Path
R=str(Path(__file__).resolve().parent.parent);S=R+'/site/kic-tour';P=S+'/public';shutil.rmtree(R+'/site',ignore_errors=True);os.makedirs(P+'/tex');os.makedirs(P+'/vendor');os.makedirs(P+'/fonts');os.makedirs(S+'/.github/workflows')
W=R+'/web'
for f in('tour.js','people.js','scene.json','geometry.json','light.webp','gmask.png'):shutil.copy(f'{W}/{f}',P)
m=json.load(open(W+'/scene.json'));names={x['tex'] for x in m['meshes'] if x['tex']}|{'sky','tree','shrub','panoA','panoB'}
for t in names:shutil.copy(f'{W}/tex/{t}.webp',P+'/tex')
for d in('vendor','fonts'):shutil.copytree(f'{W}/{d}',f'{P}/{d}',dirs_exist_ok=True)
css=''
for fam,k,ws in(('Reem Kufi','reem-kufi',(600,)),('Figtree','figtree',(400,500,600))):
    for w in ws:css+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(fonts/{k}-latin-{w}-normal.woff2) format('woff2')}}\n"
h=open(W+'/index.html',encoding='utf8').read()
h=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',h);h=h.replace('<style>','<style>\n'+css,1)
h=re.sub(r'\n?\s*<claude-share.*?</claude-share>','',h,flags=re.S)
h=re.sub(r'<meta name="claude:search" content="[^"]*">','',h)
h=h.replace('https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js','vendor/three.min.js').replace('<script src="vendor','<script>window.KIC_SITE = true;</script>\n<script src="vendor')
D='Walk through the KNUST Islamic Centre in 3D: the prayer halls, forecourt, basement offices and lawns. Works on phones and computers.'
h=h.replace('<style>',f'''<meta name="description" content="{D}">
<meta property="og:type" content="website"><meta property="og:title" content="KNUST Islamic Centre tour"><meta property="og:description" content="{D}">
<meta property="og:image" content="https://kic-tour-public.vercel.app/preview.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17301f"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><link rel="manifest" href="manifest.webmanifest">
<style>''',1)
h=h.replace('</body>','''<noscript>This 3D tour needs JavaScript turned on.</noscript>
<script>if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js');</script>
</body>''')
open(P+'/index.html','w',encoding='utf8').write(h)
json.dump(dict(name='KNUST Islamic Centre tour',short_name='KIC tour',start_url='./',scope='./',display='standalone',background_color='#17301f',theme_color='#17301f',icons=[dict(src=f'icon-{n}.png',sizes=f'{n}x{n}',type='image/png') for n in(192,512)]),open(P+'/manifest.webmanifest','w'),indent=1)
from PIL import Image,ImageDraw
for n in(192,512):   # icon: green hip roof over an arch with a gold dome, in the building's colours
    k=4;I=Image.new('RGB',(512*k,512*k),(23,48,31));d=ImageDraw.Draw(I);z=lambda *a:[v*k for v in a]
    d.ellipse(z(196,96,316,216),fill=(227,178,95));d.rectangle(z(250,66,262,104),fill=(227,178,95));d.polygon(z(150,178,362,178,436,250,76,250),fill=(122,160,70));d.rectangle(z(76,246,436,262),fill=(60,96,52))
    d.rectangle(z(108,262,404,430),fill=(240,230,218));d.ellipse(z(186,292,326,432),fill=(184,103,76));d.rectangle(z(186,362,326,430),fill=(184,103,76));d.rectangle(z(76,430,436,446),fill=(207,156,134))
    I.resize((n,n),Image.LANCZOS).save(f'{P}/icon-{n}.png')
shutil.copy(W+'/preview.jpg',P+'/preview.jpg')
files=sorted(os.path.relpath(os.path.join(a,f),P) for a,_,fs in os.walk(P) for f in fs if not f.endswith('.txt') and f!='preview.jpg')
v=hashlib.sha256(b''.join(open(f'{P}/{f}','rb').read() for f in files)).hexdigest()[:10]
open(P+'/sw.js','w').write(f'''// Keeps the tour on the phone after the first visit, so later visits use almost no data and work offline.
const V = 'kic-{v}';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('kic-') && n !== V).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {{
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  const save = r => {{ if (r.ok) {{ const c = r.clone(); caches.open(V).then(k => k.put(e.request, c)); }} return r; }};
  if (e.request.mode === 'navigate') e.respondWith(fetch(e.request).then(save).catch(() => caches.match(e.request).then(r => r || caches.match('./'))));
  else e.respondWith(caches.open(V).then(k => k.match(e.request)).then(r => r || fetch(e.request).then(save)));
}});
''')
open(P+'/_headers','w').write('/tex/*\n  Cache-Control: public, max-age=604800\n/vendor/*\n  Cache-Control: public, max-age=31536000, immutable\n/sw.js\n  Cache-Control: no-cache\n')
open(S+'/netlify.toml','w').write('[build]\n  publish = "public"\n')
json.dump({'outputDirectory':'public'},open(S+'/vercel.json','w'))
open(S+'/.github/workflows/deploy.yml','w').write('''name: Publish the tour
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: true
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@v4
      - id: pages
        uses: actions/configure-pages@v5
      - name: Point the link preview at the live address
        env:
          BASE: ${{ steps.pages.outputs.base_url }}
        run: sed -i "s#content=\\"preview.jpg\\"#content=\\"$BASE/preview.jpg\\"#" public/index.html
      - uses: actions/upload-pages-artifact@v3
        with:
          path: public
      - id: deployment
        uses: actions/deploy-pages@v4
''')
open(S+'/README.md','w').write('''# KNUST Islamic Centre tour

A 3D walk through the KNUST Islamic Centre (KIC). It is a static website: no server, database, build step or API key.

## Put it online

**GitHub Pages (free)**

1. Create an empty public repository called `kic-tour`.
2. Push these files to its `main` branch.
3. Go to Settings, then Pages, and set Source to **GitHub Actions**. If the first run failed, re-run it from the Actions tab.
4. The site opens at `https://YOUR-USERNAME.github.io/kic-tour/`.

**Netlify (free, no Git needed)**

Sign in, then drag the `public` folder onto https://app.netlify.com/drop.

**Your own site, such as gmsaknust.org/kic**

Upload everything inside `public` to a folder named `kic` on that server. All links are relative, so any folder works. It must be served over https for offline use.

For any host except GitHub Pages, edit `public/index.html` and change `content="preview.jpg"` to the full address of that image, so WhatsApp and other apps can show the preview picture.

## Try it on your computer

`cd public && python3 -m http.server 8000`, then open http://localhost:8000. Opening `index.html` directly won't work.

## Link to a place

Add the place name to the address, for example `#gmsa-office`, `#library`, `#sisters-prayer-area` or `#road-entrance`.

## Files

- `index.html`: page, styles and buttons
- `tour.js`: loading, walking, camera, map and the `PLACES` list
- `people.js`: the two characters
- `scene.json`, `geometry.json`, `light.webp`: the building and its baked light
- `tex/`: surfaces cut from photos and videos of the building

## Accuracy

The outside and main plan were measured from walk-round videos. The basement room order follows a description from someone who knows the building. Room sizes and furniture in the basement, parking bays, the road and neighbouring buildings are approximate.

Libraries: three.js (MIT). Fonts: Reem Kufi and Figtree (SIL OFL).
''')
print(v,len(files))
