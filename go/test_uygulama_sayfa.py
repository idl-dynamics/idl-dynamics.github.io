#!/usr/bin/env python3
"""Uygulama sayfaları (Gradika, Eda, Ebato): diller aynı içerikte mi, uygulamadaki adlarla uyuyor mu, dosyalar üretilmiş mi."""
import json
import re
import unittest

import buttonword
import ebato
import eda
import gradika
import loopglow
import quackpond
import uygulama_sayfa as S

APPS = next((k / "applications" for k in S.KOK.parents if (k / "applications").is_dir()), S.KOK.parent / "applications")   # ayrı worktree'de de bulunur


class Ortak:
    BAGLANTI = ["baglanti.dart"]   # adreslerin yazdığı dosya

    def test_diller_es(self):
        t = self.U.METIN["tr"]
        for dil, m in self.U.METIN.items():
            self.assertEqual(set(m), set(t), dil)
            for b in ("p", "t"):
                self.assertEqual([[type(x) for x in g] for _, g in m[b]], [[type(x) for x in g] for _, g in t[b]], f"{dil} {b}")
                bag = lambda k: [re.findall(r'href="([^"]+)"', str(g)) for _, g in k[b]]
                self.assertEqual(bag(m), bag(t), f"{dil} {b} bağlantı")
                self.assertEqual([re.findall(r"\b12\b", str(g)) for _, g in m[b]], [re.findall(r"\b12\b", str(g)) for _, g in t[b]], dil)
            self.assertEqual(len(re.findall("unity.com/legal", str(m["p"]))), 1, f"{dil}: reklam bölümü yok")
            self.assertNotRegex(str(m), r"(?<!/)\b(Eda|Ebato)\b|\{(koru|sen)\}", dil)
            self.assertEqual([len(m["ozet"]), len(m["ozellik"])], [3, 4], dil)

    def test_dosyalar_guncel(self):
        for yol, icerik in S.dosyalar(self.U).items():
            self.assertEqual((S.KOK / yol).read_text(), icerik, yol)
        s = (S.KOK / "sitemap.xml").read_text()
        self.assertEqual(S.sitemap(self.U, s), s)
        self.assertEqual(s.count(f"/{self.U.KOD}/"), 3 * len(self.U.METIN))

    def test_ic_baglantilar(self):
        for yol, icerik in S.dosyalar(self.U).items():
            for b in re.findall(rf'(?:href|src)="(/{self.U.KOD}/[^"]*)"', icerik):
                p = S.KOK / b.strip("/")
                self.assertTrue(p.is_file() or (p / "index.html").is_file() or p.with_suffix(".html").is_file(), f"{yol} → {b}")

    def test_uygulamayla_uyum(self):
        lib = APPS / self.KLASOR / "uygulama/lib"
        if not lib.exists():
            self.skipTest("uygulama kaynağı yok")
        kaynak = (lib / "metin/metin.dart").read_text()

        def ad(anahtar):
            return re.findall(r"'([^']*)'", re.search(rf"get {anahtar} =>\s*_\((.*?)\);", kaynak, re.S)[1])
        diller = re.findall(r"^  (\w{2})\('", kaynak + "".join(p.read_text() for p in (lib / "metin").glob("*.dart")), re.M)
        for dil in self.U.METIN:
            i = diller.index(dil)
            m = self.U.METIN[dil]
            self.assertEqual(m["gizlilik"], ad("gizlilik")[i])
            self.assertEqual(m["kosullar"], ad("kosullar")[i])
            for dugme in self.DUGMELER:
                self.assertIn(ad(dugme)[i], str(m["p"]) + str(m["ozellik"]), f"{dil} {dugme}")
        ayar = "".join((lib / f).read_text() for f in self.BAGLANTI)
        self.assertIn(f"{S.ALAN}/{self.U.KOD}", ayar)
        self.assertIn(S.POSTA, ayar)


class ReklamAyari(unittest.TestCase):
    def test_ayar_dosyalari(self):
        """Uygulamanın okuduğu dosya: iki platformda üçer dolu kimlik, hiçbiri başka yerde yinelenmez."""
        gorulen = []
        for kod in ("eda", "ebato", "gradika"):
            a = json.loads((S.KOK / f"reklam/{kod}.json").read_text())
            self.assertIs(type(a["acik"]), bool)
            for p in ("android", "ios"):
                self.assertEqual(set(a[p]), {"uygulama", "banner", "gecis"})
                gorulen += a[p].values()
        self.assertTrue(all(gorulen))
        self.assertEqual(len(set(gorulen)), 18)


class Gradika(Ortak, unittest.TestCase):
    U, KLASOR, DUGMELER = gradika, "kagit_okuma", ["ayarlar", "reklamIlgi"]


class Eda(Ortak, unittest.TestCase):
    U, KLASOR, DUGMELER = eda, "kaza_defteri", ["ayarlar", "yedekAl", "yedekYukle", "hepsiniSil", "birGunluk", "konumKullan"]

    def test_kaydedilmeyen_gercekten_kaydedilmiyor(self):
        """Sayfa «doğum tarihin ve âdet günlerin kaydedilmez» diyor; deftere yazılan alanlarda bunlar olmamalı."""
        kok = APPS / "kaza_defteri/paketler/defter/lib/src"
        if not kok.exists():
            self.skipTest("uygulama kaynağı yok")
        for f in ("defter.dart", "depo.dart"):
            self.assertIsNone(re.search(r"dogum|dusum|BorcGirdisi", (kok / f).read_text(), re.I), f)


class Ebato(Ortak, unittest.TestCase):
    U, KLASOR = ebato, "foto_olcu"
    DUGMELER = ["ayarlar", "yedekAl", "yedekYukle", "silinenler", "cek", "pdfGonder", "reklamIlgi"]

    def test_soylenen_davranis_kodda(self):
        """Sayfa «30 gün», «3 iş», «buluta girmez» diyor; üçü de kodda durmalı."""
        kok = APPS / "foto_olcu"
        if not kok.exists():
            self.skipTest("uygulama kaynağı yok")
        oku = lambda y: (kok / y).read_text()
        self.assertIn("silinenSaklama = Duration(days: 30)", oku("paketler/is_defteri/lib/src/depo.dart"))
        self.assertRegex("".join(p.read_text() for p in (kok / "paketler/is_defteri/lib").rglob("*.dart")), r"int ucretsizIs = 3;")
        self.assertIn("isExcludedFromBackup = true", oku("uygulama/ios/Runner/AppDelegate.swift"))
        self.assertIn('<exclude domain="root"', oku("uygulama/android/app/src/main/res/xml/veri_tasima.xml"))



class Loopglow(Ortak, unittest.TestCase):
    U, KLASOR, DUGMELER = loopglow, "yorunge", ["gununParkuru", "reklamIlgi"]


class Buttonword(Ortak, unittest.TestCase):
    U, KLASOR, DUGMELER = buttonword, "dugme", ["gununHalkasi", "reklamIlgi"]


class Quackpond(Ortak, unittest.TestCase):
    U, KLASOR, DUGMELER = quackpond, "ordek", ["gununGolu", "reklamIlgi"]


if __name__ == "__main__":
    unittest.main()
