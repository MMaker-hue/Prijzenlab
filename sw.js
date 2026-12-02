/* Prijzenlab service worker: maakt de app offline bruikbaar. Verhoog VERSIE bij elke update van index.html. */
const VERSIE = "prijzenlab-v2";
const BESTANDEN = ["./", "./index.html", "./manifest.webmanifest", "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png", "./apple-touch-icon.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSIE).then(c => c.addAll(BESTANDEN)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSIE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  // Eigen bestanden: eerst netwerk (zodat updates doorkomen), anders de opgeslagen versie
  if (url.origin === location.origin){
    e.respondWith(fetch(req).then(res => { const kopie = res.clone(); caches.open(VERSIE).then(c => c.put(req, kopie)); return res; })
      .catch(() => caches.match(req).then(r => r || caches.match("./index.html"))));
    return;
  }
  // Lettertypes van Google: uit de cache als dat kan
  if (url.hostname.endsWith("fonts.googleapis.com") || url.hostname.endsWith("fonts.gstatic.com")){
    e.respondWith(caches.match(req).then(r => r || fetch(req).then(res => { const kopie = res.clone(); caches.open(VERSIE).then(c => c.put(req, kopie)); return res; })));
  }
});
