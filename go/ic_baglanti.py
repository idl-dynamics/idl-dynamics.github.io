#!/usr/bin/env python3
"""Sınav sayfalarının iç bağlantıları, kaynak etiketi ve iPhone uygulama bandı (23.12 ölçümü: YKS/YDS/LGS geri sayımına hiçbir sayfadan
bağlantı yoktu; 345 soru sayfasından gelen tıklama ayırt edilemiyordu; soru sayfalarında App Store bandı yoktu).

Üç üretici (uret_tanitim.py, sirket/araclar/soru_sayfasi.py, geri_sayim.py) koştuktan SONRA çalışır; yinelenince aynı sonuç.
  1. tanıtım + soru dizini → geri sayım ve örnek sorular      2. /go/<ad>/ → /go/<ad>/?r=soru (yalnız soru sayfalarında)
  3. <meta name="apple-itunes-app"> yalnız App Store'da yayında olan uygulamada (go/uret.py GO; yayında değilse band silinir)
  4. soru sayfası: şıkka dokununca sonuç (soru/coz.js) + «Sonraki soru» (konu içinde sırayla, konu bitince sonraki konu; sonda başa döner)
     24.12: 280 soru sayfasında şıklar dokunulmazdı ve başka soruya bağlantı yoktu, ziyaretçi tek soruda kalıyordu.
  python3 go/ic_baglanti.py [--denetle]"""
import importlib.util
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
SINAV = {"kpss": "KPSS", "ales": "ALES", "dgs": "DGS", "yks": "YKS", "yds": "YDS", "lgs": "LGS"}
BAS, SON = "<!-- ic-baglanti -->", "<!-- /ic-baglanti -->"
BAND = re.compile(r'<meta name="apple-itunes-app"[^>]*>\n?')


def go_oku():
    sp = importlib.util.spec_from_file_location("uret", KOK / "go" / "uret.py")
    u = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(u)
    return u.GO


def band(s, ios):
    """Saf: App Store'da yayındaki uygulamanın bandı; yayında değilse sayfada band kalmaz."""
    s = BAND.sub("", s)
    if not ios:
        return s
    no = re.search(r"/id(\d+)", ios)[1]
    return s.replace("</head>", f'<meta name="apple-itunes-app" content="app-id={no}">\n</head>', 1)


def blok(s, metin, once):
    """Saf: işaretli bağlantı bloğu; varsa yenilenir, yoksa `once` metninden hemen önce konur."""
    yeni = f"{BAS}{metin}{SON}"
    if BAS in s:
        return re.sub(re.escape(BAS) + ".*?" + re.escape(SON), lambda _: yeni, s, count=1, flags=re.S)
    assert s.count(once) >= 1, f"yer bulunamadı: {once}"
    return s.replace(once, yeni + once, 1)


COZ_BAS, COZ_SON = "<!-- coz -->", "<!-- /coz -->"


def coz(s, sonraki):
    """Saf: soru sayfasına «Sonraki soru» bağlantısı ve şık betiği; yinelenince aynı sonuç."""
    s = re.sub(re.escape(COZ_BAS) + ".*?" + re.escape(COZ_SON), "", s, flags=re.S)
    assert s.count('<a class="cta"') == 1 and "Doğru cevap:" in s, "soru sayfası biçimi değişmiş"
    ek = f'{COZ_BAS}<p><a href="{sonraki}"><b>Sonraki soru →</b></a></p><script src="/soru/coz.js" defer></script>{COZ_SON}'
    return s.replace('<a class="cta"', ek + '<a class="cta"', 1)


def isle(yol, s, ad, ios):
    """Saf: tek sayfanın yeni hâli."""
    et, geri = SINAV[ad], f"/{ad}-2027-kac-gun-kaldi/"
    sayim, ornek = f'<a href="{geri}">{et} 2027 kaç gün kaldı?</a>', f'<a href="/soru/{ad}/">{et} çözümlü örnek sorular</a>'
    if (KOK / f"{ad}-deneme-pdf" / "index.html").exists():
        ornek += f' · <a href="/{ad}-deneme-pdf/">Ücretsiz {et} denemesi (PDF)</a>'
        if yol == f"{ad}-deneme-pdf/index.html":
            s = blok(s, f'<p>{sayim} · <a href="/soru/{ad}/">{et} çözümlü örnek sorular</a></p>', "</main>")
        elif yol == f"soru/{ad}/index.html":
            sayim += f' · <a href="/{ad}-deneme-pdf/">Ücretsiz {et} denemesi (PDF)</a>'
    if yol.startswith("soru/"):
        s = re.sub(rf"""(href=["'])/go/{ad}/(["'])""", rf"\1/go/{ad}/?r=soru\2", s)
        s = blok(s, f"<p>{sayim}</p>", "<footer>")
    elif yol == f"{ad}/index.html":
        s = blok(s, f'<p class="not">{sayim} · {ornek}</p>\n', '  <p class="not">')
    return band(s, ios)


def sayfalar(ad):
    pdf = KOK / f"{ad}-deneme-pdf" / "index.html"
    return [*([pdf] if pdf.exists() else []), KOK / ad / "index.html", KOK / f"{ad}-2027-kac-gun-kaldi" / "index.html", *sorted((KOK / "soru" / ad).rglob("*.html"))]


def main(argv=None):
    denetle = "--denetle" in (sys.argv[1:] if argv is None else argv)
    go, degisen, toplam = go_oku(), 0, 0
    for ad in SINAV:
        sorular = [f for f in sayfalar(ad) if f.parent.parent.name == ad and f.name != "index.html"]
        sonraki = dict(zip(sorular, sorular[1:] + sorular[:1]))
        for f in sayfalar(ad):
            eski = f.read_text(encoding="utf-8")
            yeni = isle(f.relative_to(KOK).as_posix(), eski, ad, go[ad][2])
            if f in sonraki:
                yeni = coz(yeni, "/" + sonraki[f].relative_to(KOK).as_posix())
            toplam += 1
            if yeni != eski:
                degisen += 1
                if not denetle:
                    f.write_text(yeni, encoding="utf-8")
    print(f"{toplam} sayfa · {'eksik' if denetle else 'değişen'} {degisen}")
    return 1 if denetle and degisen else 0


if __name__ == "__main__":
    sys.exit(main())
