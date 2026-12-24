// Keeps the tour on the phone after the first visit, so later visits use almost no data and work offline.
const V = 'kic-003cd8177e';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('kic-') && n !== V).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  const save = r => { if (r.ok) { const c = r.clone(); caches.open(V).then(k => k.put(e.request, c)); } return r; };
  if (e.request.mode === 'navigate') e.respondWith(fetch(e.request).then(save).catch(() => caches.match(e.request).then(r => r || caches.match('./'))));
  else e.respondWith(caches.open(V).then(k => k.match(e.request)).then(r => r || fetch(e.request).then(save)));
});
