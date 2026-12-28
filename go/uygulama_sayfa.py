#!/usr/bin/env python3
"""Uygulama sayfaları (tanıtım, gizlilik, koşul): ortak kalıp. Metin uygulamanın kendi dosyasında (go/gradika.py, go/eda.py).

Uygulama dosyası şunları verir: AD, KOD, RENK (açık, koyu), TARIH, METIN {dil: …}; `main(modül)` üretir ya da denetler."""
import html
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
ALAN = "https://idldynamics.com"
POSTA = "idldynamics@gmail.com"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
M = f'<a href="mailto:{POSTA}">{POSTA}</a>'


def E(ad):
    return f'<a href="{EULA}">{ad}</a>'


STIL = """
:root{color-scheme:light dark;--ana:@ACIK@;--zemin:#F6F8F7;--kart:#fff;--yazi:#17211E;--soluk:#55625E;--cizgi:#DDE5E2}
@media (prefers-color-scheme:dark){:root{--ana:@KOYU@;--zemin:#0F1513;--kart:#18201D;--yazi:#E9F0ED;--soluk:#A6B4AF;--cizgi:#2B3733}}
*{box-sizing:border-box}
body{margin:0;background:var(--zemin);color:var(--yazi);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
main{max-width:680px;margin:0 auto;padding:40px 20px 64px}
header a{display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:18px;color:var(--yazi);text-decoration:none}
header img{width:36px;height:36px;border-radius:8px}
h1{font-size:30px;line-height:1.2;margin:28px 0 8px;text-wrap:balance}
h2{font-size:18px;margin:32px 0 6px}
p{margin:0 0 10px}ul{margin:0 0 10px;padding-left:22px}
.soluk{color:var(--soluk)}
.ozet{background:var(--kart);border:1px solid var(--cizgi);border-radius:12px;padding:16px 20px;margin:24px 0}
.ozet ul{margin:6px 0 0}
a{color:var(--ana)}a:focus-visible{outline:2px solid var(--ana);outline-offset:3px}
footer{border-top:1px solid var(--cizgi);margin-top:48px;padding-top:20px;font-size:14px;color:var(--soluk)}
nav{display:flex;flex-wrap:wrap;gap:4px 18px;margin-bottom:12px}nav a{padding:6px 0}
""".strip()


def _govde(parcalar):
    return "\n".join("<ul>" + "".join(f"<li>{x}</li>" for x in p) + "</ul>" if isinstance(p, list) else f"<p>{p}</p>" for p in parcalar)


def sayfa(uyg, dil, tur):
    """Saf: uygulama tanımı + dil + tür (index|privacy|terms) → tam HTML."""
    metin, ad_, kod = uyg.METIN, uyg.AD, uyg.KOD
    site = f"{ALAN}/{kod}"
    stil = STIL.replace("@ACIK@", uyg.RENK[0]).replace("@KOYU@", uyg.RENK[1])
    m = metin[dil]
    uc = "" if tur == "index" else tur
    baslik = {"index": f"{ad_} · {m['baslik']}", "privacy": f"{m['gizlilik']} · {ad_}", "terms": f"{m['kosullar']} · {ad_}"}[tur]
    if tur == "index":
        ic = f"<h1>{m['baslik']}</h1>\n<p class=\"soluk\">{m['slogan']}</p>\n"
        ic += "\n".join(f"<h2>{a}</h2>\n<p>{b}</p>" for a, b in m["ozellik"]) + f"\n<p class=\"ozet\">{m['yakinda']}</p>"
    else:
        ad, bol = (m["gizlilik"], m["p"]) if tur == "privacy" else (m["kosullar"], m["t"])
        ic = f"<h1>{ad}</h1>\n<p class=\"soluk\">{m['tarih']}</p>\n"
        if tur == "privacy":
            ic += f"<div class=\"ozet\"><strong>{m['kisaca']}</strong>{_govde([m['ozet']])}</div>\n"
        ic += "\n".join(f"<h2>{i}. {a}</h2>\n{_govde(b)}" for i, (a, b) in enumerate(bol, 1))
    diller = " ".join(f'<a href="/{kod}/{d}/{uc}" lang="{d}" hreflang="{d}">{metin[d]["ad"]}</a>' for d in metin if d != dil)
    alt = "\n".join(f'<link rel="alternate" hreflang="{d}" href="{site}/{d}/{uc}">' for d in metin)
    return f"""<!DOCTYPE html>
<html lang="{'pt-BR' if dil == 'pt' else dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{baslik}</title>
<meta name="description" content="{html.escape(m['slogan'])}">
<link rel="canonical" href="{site}/{dil}/{uc}">
{alt}
<link rel="alternate" hreflang="x-default" href="{site}/en/{uc}">
<link rel="icon" href="/{kod}/simge.png">
<style>
{stil}
</style>
</head>
<body>
<main>
<header><a href="/{kod}/{dil}/"><img src="/{kod}/simge.png" alt="" width="36" height="36">{ad_}</a></header>
{ic}
<footer>
<nav><a href="/{kod}/{dil}/privacy">{m['gizlilik']}</a> <a href="/{kod}/{dil}/terms">{m['kosullar']}</a> <a href="mailto:{POSTA}">{POSTA}</a></nav>
<nav>{diller}</nav>
© 2026 IDL Dynamics
</footer>
</main>
</body>
</html>
"""


def dosyalar(uyg):
    d = {f"{uyg.KOD}/{dil}/{tur}.html": sayfa(uyg, dil, tur) for dil in uyg.METIN for tur in ("index", "privacy", "terms")}
    d[f"{uyg.KOD}/index.html"] = sayfa(uyg, "en", "index")
    return d


def sitemap(uyg, eski):
    """Saf: site haritasına eksik adresleri ekler, olanın tarihini yeniler; yinelenince aynı sonuç."""
    ek = [f"{ALAN}/{uyg.KOD}/{dil}/{uc}" for dil in uyg.METIN for uc in ("", "privacy", "terms")]
    for u in ek:
        eski = re.sub(rf"(<loc>{re.escape(u)}</loc><lastmod>)[^<]*", rf"\g<1>{uyg.TARIH}", eski)
    yeni = "".join(f"  <url><loc>{u}</loc><lastmod>{uyg.TARIH}</lastmod></url>\n" for u in ek if f"<loc>{u}</loc>" not in eski)
    return eski.replace("</urlset>", yeni + "</urlset>")


def main(uyg):
    hedef = dosyalar(uyg)
    hedef["sitemap.xml"] = sitemap(uyg, (KOK / "sitemap.xml").read_text())
    fark = [y for y, s in hedef.items() if not (KOK / y).exists() or (KOK / y).read_text() != s]
    if "--denetle" in sys.argv:
        print("✗ üretilmemiş: " + ", ".join(fark) if fark else f"✓ {len(hedef)} dosya güncel")
        return 1 if fark else 0
    for y in fark:
        (KOK / y).parent.mkdir(parents=True, exist_ok=True)
        (KOK / y).write_text(hedef[y])
    print(f"✓ {len(fark)} dosya yazıldı")
    return 0
