#!/usr/bin/env python3
"""Tanıtım sayfası herkese aynı içeriği gösterir; mağazaya tek adım yalnız go/<ad>/ bağlantısındadır (HD-1017)."""
import importlib.util
import re
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
SAYFALAR = "approva ales dgs kpss lgs lulusin rozet sinavkocu yds yks".split()


def oku(yol):
    return (KOK / yol / "index.html").read_text(encoding="utf-8")


class Yonlenme(unittest.TestCase):
    def test_tanitim_sayfasi_yonlendirmez(self):
        kotu = [a for a in SAYFALAR if re.search(r"location\.(replace|assign|href\s*=)|http-equiv=.refresh", oku(a))]
        self.assertEqual(kotu, [])

    def test_go_baglantisi_yonlendirir(self):
        self.assertEqual([a for a in SAYFALAR if "location.replace" not in oku("go/" + a)], [])

    def test_magaza_dugmesi_duruyor(self):
        self.assertEqual([a for a in SAYFALAR if 'class="rozetler"' not in oku(a) and 'id="android"' not in oku(a)], [])

    def test_uretici_kaynak_etiketi_basar(self):  # HD-1211: yeniden üretim indirme kaynağını siliyordu
        sp = importlib.util.spec_from_file_location("t", KOK / "go" / "uret_tanitim.py")
        t = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(t)
        self.assertIn("ct=site", t.rozetler("https://apps.apple.com/app/id1", "x", "tr"))
        self.assertEqual([a for a in SAYFALAR if re.search(r'id="ios" href="[^"?]*"', oku(a))], [])

    def test_uretici_betik_eklemez(self):
        sp = importlib.util.spec_from_file_location("t", KOK / "go" / "uret_tanitim.py")
        t = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(t)
        s = oku("kpss")
        y = t.rozet_yenile(s, "https://apps.apple.com/x", "a.b")
        self.assertNotIn("location.replace", y)
        self.assertIn('class="sss"', y)
        self.assertNotIn("location.replace", t.yeni_sayfa("lgs", t.YENI["lgs"], None, None, "", True))


if __name__ == "__main__":
    unittest.main()
