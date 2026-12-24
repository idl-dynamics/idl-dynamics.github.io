#!/usr/bin/env python3
"""Her tanıtım/soru/geri sayım sayfası paylaşılınca başlık ve görselle görünür (go/paylasim.py)."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paylasim as P  # noqa: E402

BOS = '<html><head><title>A &amp; B</title><meta name="description" content="o&#x27;z"></head><body></body></html>'


class Paylasim(unittest.TestCase):
    def test_kirmizi_ornek(self):
        """Etiketsiz sayfa (24.12'deki 416 sayfanın hâli) tamamlanır; ikinci koşu aynı sonucu verir."""
        y = P.isle("soru/kpss/x/index.html", BOS)
        for a in ("og:title", "og:description", "og:url", "og:image", "max-image-preview:large", "summary_large_image"):
            self.assertIn(a, y)
        self.assertIn('content="A &amp; B"', y)
        self.assertEqual(P.isle("soru/kpss/x/index.html", y), y)

    def test_var_olana_dokunmaz(self):
        s = BOS.replace("</head>", '<meta property="og:title" content="Özel"></head>')
        y = P.isle("kpss/index.html", s)
        self.assertEqual(y.count('property="og:title"'), 1)
        self.assertIn('content="Özel"', y)

    def test_kendi_kapagi_olan_sayfa(self):
        s = BOS.replace("</head>", '<meta property="og:image" content="https://idldynamics.com/kpss-deneme-pdf/kapak.png"></head>')
        y = P.isle("kpss-deneme-pdf/index.html", s)
        self.assertNotIn("og:image:width", y)
        self.assertEqual(y.count('property="og:image"'), 1)

    def test_iki_isleyici_birbirini_bozmaz(self):
        """ic_baglanti.py ile sıra fark etmez (24.12: aynı yere yazınca 65 sayfa «güncel değil» görünüyordu)."""
        import ic_baglanti as I
        for f in (I.sayfalar("kpss")[1], I.sayfalar("lgs")[-1]):
            yol, s = f.relative_to(P.KOK).as_posix(), f.read_text(encoding="utf-8")
            ad, ios = yol.replace("/", " ").split()[0 if not yol.startswith("soru/") else 1], "https://apps.apple.com/app/id1234567890"
            a, b = P.isle(yol, I.isle(yol, s, ad, ios)), I.isle(yol, P.isle(yol, s), ad, ios)
            self.assertEqual(a, b, yol)

    def test_kapsam_disi(self):
        for yol in ("kpss-privacy.html", "go/kpss/index.html", "idlreach/index.html"):
            self.assertEqual(P.isle(yol, BOS), BOS, yol)
        s = BOS.replace("</head>", '<meta name="robots" content="noindex"></head>')
        self.assertEqual(P.isle("kpss/index.html", s), s)

    def test_tekil_soru_sayfasi_kapsamda(self):
        """Asıl paylaşılan sayfalar bunlar; ilk yazımda yalnız index.html tarandığı için 281'i dışarıda kalmıştı."""
        self.assertEqual(P.gorsel("soru/ales/denklemler/q054a5a82224f.html"), "ales-soru")

    def test_gorsel_adresi_depoda_var(self):
        for f in P.KOK.glob("**/*.html"):
            for a in re.findall(r'og:image" content="https://idldynamics\.com/([^"]+)"', f.read_text(encoding="utf-8")):
                self.assertTrue((P.KOK / a).exists(), f"{f.name}: {a}")

    def test_site_guncel(self):
        self.assertEqual(P.main(["--denetle"]), 0)

    def test_gorsel_olcusu(self):
        """JPEG başlığından ölçü: Discover en az 1200 genişlik ister; WhatsApp büyük dosyayı göstermez (<300 KB)."""
        for f in (P.KOK / "paylasim").glob("*.jpg"):
            b = f.read_bytes()
            m = re.search(rb"\xff[\xc0\xc2]\x00.\x08(..)(..)", b, re.S)
            self.assertEqual((int.from_bytes(m[2], "big"), int.from_bytes(m[1], "big")), (P.EN, P.BOY), f.name)
            self.assertLess(len(b), 300_000, f.name)


if __name__ == "__main__":
    unittest.main()
