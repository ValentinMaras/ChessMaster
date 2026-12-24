// Service Worker: macht die App offline nutzbar.
// Seite, Engine, Kurs und Aufgaben: zuerst aus dem Netz (immer aktuell), offline aus dem Speicher.
// Schriften und Symbole: zuerst aus dem Speicher.
// Bei jeder neuen Version VERSION hochzählen, dann werden alte Speicher gelöscht.
const VERSION = 'schach-2026-12-24-2';
const FILES = ["./", "index.html", "engine.js", "kurs.json", "puzzles.json", "manifest.json", "fonts/fonts.css", "fonts/jost-latin-400-normal.woff2", "fonts/jost-latin-500-normal.woff2", "fonts/jost-latin-600-normal.woff2", "holz/buche.jpg", "holz/feld-hell.jpg", "holz/feld-dunkel.jpg", "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-512.png", "icons/apple-touch-icon.png", "icons/favicon-32.png"];
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('schach-') && x !== VERSION).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url); if (req.method !== 'GET' || url.origin !== location.origin) return;
  const net = () => fetch(req).then(res => { if (res.ok) { const copy = res.clone(); e.waitUntil(caches.open(VERSION).then(c => c.put(req, copy))); } return res; });
  const mem = () => caches.open(VERSION).then(c => c.match(req, { ignoreSearch: true }));
  if (/\/(fonts|icons|holz)\//.test(url.pathname)) e.respondWith(mem().then(r => r || net()));
  else e.respondWith(net().catch(() => mem().then(r => r || (req.mode === 'navigate' ? caches.open(VERSION).then(c => c.match('index.html')) : Response.error()))));
});
