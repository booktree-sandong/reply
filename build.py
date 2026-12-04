#!/usr/bin/env python3
"""Owner-only reply + timetable app: copy of work/parent-reply-app with home-screen (PWA) meta added."""
import json, pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent
src = pathlib.Path("/workspace/work/parent-reply-app/index.html").read_text(encoding="utf-8")

META = '''<meta name="theme-color" content="#FAF8F4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#151916" media="(prefers-color-scheme: dark)">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="책나무 답장">
<meta name="application-name" content="책나무 답장">
<meta name="robots" content="noindex, nofollow, noarchive">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon.svg" type="image/svg+xml">
'''

anchor = '<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">'
assert anchor in src
html = src.replace(anchor, anchor + "\n" + META, 1)
(ROOT / "index.html").write_text(html, encoding="utf-8")


def icon(size):
    S = size * 4
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=(45, 90, 61, 255))
    d.rounded_rectangle([S * 0.20, S * 0.22, S * 0.80, S * 0.66], radius=int(S * 0.10), fill=(255, 255, 255, 255))
    d.polygon([(S * 0.34, S * 0.64), (S * 0.34, S * 0.80), (S * 0.50, S * 0.64)], fill=(255, 255, 255, 255))
    for cx in (0.34, 0.50, 0.66):
        d.ellipse([S * cx - S * 0.035, S * 0.405, S * cx + S * 0.035, S * 0.475], fill=(45, 90, 61, 255))
    return img.resize((size, size), Image.LANCZOS)

for size, name in [(180, "icon-180.png"), (192, "icon-192.png"), (512, "icon-512.png")]:
    icon(size).save(ROOT / name)

(ROOT / "icon.svg").write_text("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-label="책나무 답장">
  <rect width="512" height="512" rx="113" fill="#2D5A3D"/>
  <rect x="102" y="113" width="308" height="225" rx="52" fill="#ffffff"/>
  <polygon points="174,328 174,410 256,328" fill="#ffffff"/>
  <circle cx="174" cy="226" r="18" fill="#2D5A3D"/><circle cx="256" cy="226" r="18" fill="#2D5A3D"/><circle cx="338" cy="226" r="18" fill="#2D5A3D"/>
</svg>
""", encoding="utf-8")

manifest = {
    "name": "책나무 학부모 답장 · 차량시간표",
    "short_name": "책나무 답장",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#FAF8F4",
    "theme_color": "#2D5A3D",
    "lang": "ko",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        {"src": "icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"},
    ],
}
(ROOT / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("built reply app", (ROOT / "index.html").stat().st_size, "bytes")
