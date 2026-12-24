#!/usr/bin/env python3
"""Paylaşım görselleri: 1200×675, simge + ad + tek cümle. Yalnız simge, renk ya da cümle değişince elle koşar.
  ~/development/sosyal/.venv/bin/python go/paylasim_gorsel.py [ad …]"""
import base64
import html
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

KOK = Path(__file__).resolve().parents[1]
U = Path.home() / "development" / "applications"
IKON = "ios/Runner/Assets.xcassets/AppIcon.appiconset/Icon-App-1024x1024@1x.png"
# ad: (ağaç, uygulama adı, cümle, alt satır, zemin, yazı, vurgu)
URUN = {
    "kpss": ("kpss-tekyapi", "KPSS Sınav Koçu", "KPSS’ye her gün biraz, ama doğru çalış.", "#F1F8F4", "#0B241A", "#12704F"),
    "ales": ("ales-tekyapi", "ALES Sınav Koçu", "ALES’e her gün biraz, ama doğru çalış.", "#FBF3F5", "#2A0D16", "#8A1F3D"),
    "dgs": ("dgs-tekyapi", "DGS Sınav Koçu", "DGS’ye her gün biraz, ama doğru çalış.", "#F0F7FA", "#08222E", "#0B5F80"),
    "yks": ("yks-tekyapi", "YKS Sınav Koçu", "TYT Matematik’e her gün biraz, ama doğru çalış.", "#F5F3FC", "#1A1430", "#5B3FC4"),
    "yds": ("yds-tekyapi", "YDS Sınav Koçu", "YDS ve YÖKDİL’e her gün biraz, ama doğru çalış.", "#FCF5EF", "#2B1405", "#A64B0A"),
    "lgs": ("lgs-tekyapi", "LGS Sınav Koçu", "LGS Matematik’e her gün biraz, ama doğru çalış.", "#F3F4FC", "#10143A", "#2B338F"),
    "rozet": ("rozet-guncelleme-yayin", "ÖGG Sınav Koçu", "Özel güvenlik sınavına sakin bir koçla hazırlan.", "#F2F5FA", "#0F1B30", "#23508F"),
    "sinavkocu": ("sinav_kocu-dzl21", "Açıköğretim Sınav Koçu", "Açıköğretim derslerine soru çözerek hazırlan.", "#F3F6FC", "#10182B", "#1F4FB8"),
    "lulusin": ("lulusin-guncelleme-yayin", "Lulusin", "Latihan soal UT, setiap hari.", "#F6F5FB", "#1B1836", "#4F46E5"),
    "wordbase": ("wordbase-gizlilik/apps/wordbase_app", "WordBase", "7 tiles. 22 languages. Play friends or the world.", "#101A33", "#FFFFFF", "#FFC93C"),
    "mathdoku": ("mathdoku_x-magaza115/mathdoku_google", "Mathdoku X", "Number puzzles that make you think.", "#F4F6FA", "#111827", "#3A4FD9"),
    "idl": (None, "IDL Dynamics", "Focused mobile apps for learning, games and the classroom.", "#0B0B12", "#FFFFFF", "#8EA0FF"),
    "attendance": ("IDL-Attendance-kus5/attendance_apple", "IDL Attendance", "Roll call without the roll call.", "#121419", "#FFFFFF", "#8EA0FF"),
}
SAYFA = """<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:675px;background:{zemin};color:{yazi};font-family:'Helvetica Neue',Arial,sans-serif;padding:76px 84px;display:flex;flex-direction:column;justify-content:space-between}}
.u{{display:flex;align-items:center;gap:30px;font-size:44px;font-weight:700}}
img{{width:128px;height:128px;border-radius:29px}}
h1{{font-size:{boy}px;line-height:1.12;font-weight:800;letter-spacing:-.02em;max-width:1010px;text-wrap:balance}}
.a{{font-size:32px;color:{vurgu};font-weight:600}}</style>
<div class=u><img src="{ikon}">{ad}</div><h1>{cumle}</h1><div class=a>{alt}</div>"""


def isler():
    for k, (agac, ad, cumle, z, y, v) in URUN.items():
        yield k, agac, ad, cumle, "idldynamics.com", z, y, v
        if k in ("kpss", "ales", "dgs", "yks", "yds", "lgs"):
            s = k.upper()
            yield f"{k}-soru", agac, ad, f"Bu {s} sorusunu çözebilir misin?", "Örnek sorular, adım adım çözümleriyle", z, y, v
            yield f"{k}-sayim", agac, ad, f"{s} 2027’ye kaç gün kaldı?", "Geri sayım ve sınav tarihi", z, y, v


def main(secim):
    (KOK / "paylasim").mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        s = b.new_page(viewport={"width": 1200, "height": 675})
        for k, agac, ad, cumle, alt, z, y, v in isler():
            if secim and k not in secim:
                continue
            ikon = "data:image/png;base64," + base64.b64encode((U / agac / IKON).read_bytes()).decode() if agac else re.search(r'rel="icon" href="([^"]+)"', (KOK / "index.html").read_text(encoding="utf-8"))[1]
            s.set_content(SAYFA.format(ikon=ikon, ad=html.escape(ad), cumle=html.escape(cumle), alt=html.escape(alt), zemin=z, yazi=y, vurgu=v, boy=84 if len(cumle) < 42 else 74))
            s.wait_for_function("document.images[0].complete")
            tasma = s.evaluate("document.body.scrollHeight>675||document.body.scrollWidth>1200")
            assert not tasma, k
            s.screenshot(path=str(KOK / "paylasim" / f"{k}.jpg"), type="jpeg", quality=86)
        b.close()


if __name__ == "__main__":
    main(sys.argv[1:])
