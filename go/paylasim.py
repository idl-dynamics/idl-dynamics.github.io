#!/usr/bin/env python3
"""Paylaşım önizlemesi: her tanıtım, soru ve geri sayım sayfasına başlık + görsel etiketi.

24.12 ölçümü: 432 sayfanın hiçbirinde ürün görseli yoktu, 416'sında paylaşım başlığı da yoktu; WhatsApp/Telegram'da
yapıştırılan bağlantı düz adres görünüyordu. Google Discover da büyük görsel (≥1200 px) ve max-image-preview:large ister.

Üreticilerden (soru_sayfasi.py, geri_sayim.py) sonra çalışır; yinelenince aynı sonuç. Var olan etikete dokunmaz, yalnız eksiği ekler.
noindex sayfa, gizlilik/koşul/hesap silme sayfaları ve yönlendirme sayfaları (go/) kapsam dışı.
  python3 go/paylasim.py [--denetle]      görseller: go/paylasim_gorsel.py → paylasim/<ad>[-soru|-sayim].jpg"""
import html
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
SITE = "https://idldynamics.com"
SINAV = ("kpss", "ales", "dgs", "yks", "yds", "lgs")
URUN = SINAV + ("rozet", "sinavkocu", "lulusin", "wordbase", "mathdoku", "attendance")
BAS, SON = "<!-- paylasim -->", "<!-- /paylasim -->"
BLOK = re.compile(r"\n" + re.escape(BAS) + r".*?" + re.escape(SON) + r"\n?", re.S)
EN, BOY = 1200, 675


def gorsel(yol):
    """Saf: sayfanın göreli yolu → görsel adı; kapsam dışıysa None."""
    p = yol.split("/")
    if p[0] == "soru" and len(p) >= 3 and p[1] in SINAV and yol.endswith(".html"):
        return f"{p[1]}-soru"
    if yol == "index.html":
        return "idl"
    if p[-1] != "index.html":
        return None
    if len(p) == 2 and p[0] in URUN:
        return p[0]
    if len(p) == 2 and p[0] == "kpss-deneme-pdf":
        return "kpss-soru"
    m = re.fullmatch(r"([a-z]+)-\d{4}-kac-gun-kaldi", p[0])
    if len(p) == 2 and m and m[1] in SINAV:
        return f"{m[1]}-sayim"
    return None


def isle(yol, s):
    """Saf: sayfanın yeni metni (kapsam dışıysa aynısı)."""
    ad = gorsel(yol)
    s0 = BLOK.sub("", s)
    if ad is None or re.search(r'<meta name="robots"[^>]*noindex', s0):
        return s0
    baslik = re.search(r"<title>(.*?)</title>", s0, re.S)
    ozet = re.search(r'<meta name="description" content="([^"]*)"', s0)
    if not baslik or not ozet or s0.count("</title>") != 1:
        raise ValueError(f"{yol}: başlık ya da açıklama yok, ya da iki </title> var")
    s0 = s0.replace(f"{SITE}/og-cover.png", f"{SITE}/paylasim/idl.jpg")  # ana sayfanın gösterdiği dosya hiç yoktu (404)
    adres = f"{SITE}/{yol.removesuffix('index.html')}"
    t, d = (html.escape(html.unescape(x.group(1).strip())) for x in (baslik, ozet))
    istenen = [("name", "robots", "max-image-preview:large"), ("property", "og:type", "website"),
               ("property", "og:title", t), ("property", "og:description", d), ("property", "og:url", adres),
               ("property", "og:image", f"{SITE}/paylasim/{ad}.jpg")]
    if 'property="og:image"' not in s0 or f"/paylasim/{ad}.jpg" in s0:  # sayfanın kendi kapağı varsa ölçüsü bizimki değildir
        istenen += [("property", "og:image:width", str(EN)), ("property", "og:image:height", str(BOY)), ("property", "og:image:alt", t)]
    ek = [f'<meta {k}="{a}" content="{v}">' for k, a, v in istenen if f'{k}="{a}"' not in s0]
    s0 = s0.replace('<meta name="twitter:card" content="summary">', '<meta name="twitter:card" content="summary_large_image">')
    if 'name="twitter:card"' not in s0:
        ek.append('<meta name="twitter:card" content="summary_large_image">')
    # </title> sonrası: ic_baglanti.py kendi etiketini </head> önüne koyar; aynı yeri kullanınca iki betik birbirini bozuyordu.
    return s0.replace("</title>", f"</title>\n{BAS}{''.join(ek)}{SON}\n", 1)


def main(argv):
    denetle, degisen, kapsam, eksik = "--denetle" in argv, [], 0, set()
    for f in sorted(KOK.glob("**/*.html")):
        yol = f.relative_to(KOK).as_posix()
        if yol.startswith(".") or gorsel(yol) is None:
            continue
        kapsam += 1
        if not (KOK / "paylasim" / f"{gorsel(yol)}.jpg").exists():
            eksik.add(gorsel(yol))
        s = f.read_text(encoding="utf-8")
        y = isle(yol, s)
        if y != s:
            degisen.append(yol)
            if not denetle:
                f.write_text(y, encoding="utf-8")
    print(f"paylaşım: {kapsam} sayfa · {'güncel olmayan' if denetle else 'yazılan'} {len(degisen)} · eksik görsel {sorted(eksik) or 'yok'}")
    return 1 if eksik or (denetle and degisen) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
