"""Gera index.html, manifest.webmanifest e sw.js na raiz do repositório (que o GitHub Pages publica).
Uso:  python3 src/build.py     (precisa de Python 3, sem pacotes extras)"""
import base64, io, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
VERSION = open(os.path.join(ROOT, "VERSION")).read().strip()

def b64(path): return base64.b64encode(open(path, "rb").read()).decode()
f = lambda n: b64(os.path.join(HERE, "fonts", n))

# logo do IPE no cabeçalho (reduzida se o Pillow existir)
logo_path = os.path.join(HERE, "ipe-logo.png")
try:
    from PIL import Image
    im = Image.open(logo_path).convert("RGBA"); im.thumbnail((180, 180))
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True); logo = base64.b64encode(buf.getvalue()).decode()
except ImportError:
    logo = b64(logo_path)

html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
for k, v in {"ANDIKA400": f("andika-latin-400-normal.woff2"), "ANDIKA700": f("andika-latin-700-normal.woff2"),
             "NUNITO": f("nunito-latin-800-normal.woff2"), "PLAYWRITE": f("playwrite-br-latin-400-normal.woff2"), "BALOO": f("baloo-2-latin-700-normal.woff2"),
             "LOGO": logo, "SILENT": open(os.path.join(HERE, "silent.b64")).read().strip(), "VERSION": VERSION}.items():
    html = html.replace(f"%%{k}%%", v)
assert "%%" not in html, "sobrou marcador sem trocar"
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(html)
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(html)

manifest = {
    "id": "./", "name": "Boquinhas ABC - Colégio IPE", "short_name": "Boquinhas",
    "description": "Sons das letras e o jeito da boca, para quem está aprendendo a ler.",
    "lang": "pt-BR", "dir": "ltr", "start_url": "./", "scope": "./", "display": "standalone", "orientation": "any",
    "background_color": "#FFFDF5", "theme_color": "#8A2A33", "categories": ["education", "kids"],
    "icons": [
        {"src": "assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "assets/icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
}
json.dump(manifest, open(os.path.join(ROOT, "manifest.webmanifest"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

sw = f"""// Boquinhas ABC v{VERSION}: guarda o app no aparelho para usar sem internet
const CACHE = "boquinhas-v{VERSION}";
const FILES = ["./", "index.html", "manifest.webmanifest", "assets/icons/favicon.ico", "assets/icons/favicon-48.png", "assets/icons/apple-touch-icon.png", "assets/icons/icon-192.png", "assets/icons/icon-512.png", "assets/icons/icon-maskable-512.png"];
self.addEventListener("install", e => {{ e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); }});
self.addEventListener("activate", e => {{
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("boquinhas-") && k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
}});
self.addEventListener("fetch", e => {{
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  // rede primeiro (pega atualizações); sem internet usa a cópia guardada
  e.respondWith(fetch(e.request).then(r => {{
    if (r.ok) {{ const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }}
    return r;
  }}).catch(() => caches.match(e.request).then(r => r || caches.match("index.html"))));
}});
"""
open(os.path.join(ROOT, "sw.js"), "w").write(sw)
print("ok v" + VERSION, len(html) // 1024, "KB")
