#!/usr/bin/env python3
"""Her sınav sayfası birbirine bağlı, etiketli ve güncel bandlı (go/ic_baglanti.py)."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ic_baglanti as I  # noqa: E402


class IcBaglanti(unittest.TestCase):
    def test_sayfalar_guncel(self):
        self.assertEqual(I.main(["--denetle"]), 0)

    def test_geri_sayima_baglanti_var(self):
        for ad in I.SINAV:
            for y in (f"{ad}/index.html", f"soru/{ad}/index.html"):
                self.assertIn(f'href="/{ad}-2027-kac-gun-kaldi/"', (I.KOK / y).read_text(encoding="utf-8"), y)

    def test_baglantilarin_hedefi_var(self):
        for ad in I.SINAV:
            for f in I.sayfalar(ad):
                for h in re.findall(r"""href=["'](/[^"'?#]*)""", f.read_text(encoding="utf-8")):
                    p = I.KOK / h.lstrip("/")
                    self.assertTrue((p / "index.html").exists() if h.endswith("/") else p.exists(), f"{f}: {h}")

    def test_sonraki_soru_hepsini_dolasir(self):
        """Her sınavda «Sonraki soru» zinciri bütün soruları tek turda gezer; hiçbir soru çıkmaz sokak değil."""
        for ad in I.SINAV:
            sorular = {f.relative_to(I.KOK).as_posix() for f in (I.KOK / "soru" / ad).rglob("q*.html")}
            self.assertGreater(len(sorular), 1, ad)
            y = ilk = min(sorular)
            gezilen = set()
            while y not in gezilen:
                gezilen.add(y)
                s = (I.KOK / y).read_text(encoding="utf-8")
                self.assertEqual(s.count('src="/soru/coz.js"'), 1, y)
                m = re.search(r'href="/([^"]*)"><b>Sonraki soru', s)
                self.assertTrue(m, f"{y}: sonraki soru yok")
                y = m[1]
            self.assertEqual((y, gezilen), (ilk, sorular), ad)

    def test_yayinda_olmayana_band_yok(self):
        s = I.band('<head><meta name="apple-itunes-app" content="app-id=1">\n</head>', None)
        self.assertNotIn("apple-itunes-app", s)

    def test_yinelenince_ayni(self):
        s = "<head></head><a href='/go/yks/'>x</a><footer>"
        a = I.isle("soru/yks/index.html", s, "yks", "https://apps.apple.com/app/id5")
        self.assertEqual(a, I.isle("soru/yks/index.html", a, "yks", "https://apps.apple.com/app/id5"))
        self.assertIn("/go/yks/?r=soru", a)


if __name__ == "__main__":
    unittest.main()
