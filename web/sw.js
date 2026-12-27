const C = "natex-fuel-v13";
const SHELL = ["./", "index.html", "app.js", "style.css", "manifest.json", "icon-192.png", "natex-logo.png", "bg.webp", "icon-512.png", "apple-touch-icon.png"];
const OCR = ["splash3d.js", "ocr/worker.min.js", "ocr/eng.traineddata", "ocr/tesseract-core-simd-lstm.wasm.js", "ocr/tesseract-core-relaxedsimd-lstm.wasm.js", "ocr/tesseract-core-lstm.wasm.js"];
self.addEventListener("install", e => { e.waitUntil(caches.open(C).then(async c => { await c.addAll(SHELL); for (const f of OCR) { try { await c.add(f); } catch (x) {} } }).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const r = e.request; if (r.method !== "GET") return;
  const u = new URL(r.url); if (u.origin !== location.origin || u.pathname.startsWith("/__/")) return;
  e.respondWith(fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(C).then(c => c.put(r.mode === "navigate" ? "index.html" : r, cp)); } return res; })
    .catch(() => caches.match(r.mode === "navigate" ? "index.html" : r).then(x => x || caches.match("index.html"))));
});
