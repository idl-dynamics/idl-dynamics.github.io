#!/usr/bin/env python3
"""Uygulama sayfaları (Gradika, Eda, Ebato): diller aynı içerikte mi, uygulamadaki adlarla uyuyor mu, dosyalar üretilmiş mi."""
import re
import unittest

import ebato
import eda
import gradika
import uygulama_sayfa as S

APPS = S.KOK.parent / "applications"


class Ortak:
    BAGLANTI = ["ekran/ayarlar.dart"]   # adreslerin yazdığı dosya

    def test_diller_es(self):
        t = self.U.METIN["tr"]
        for dil, m in self.U.METIN.items():
            self.assertEqual(set(m), set(t), dil)
            for b in ("p", "t"):
                self.assertEqual([[type(x) for x in g] for _, g in m[b]], [[type(x) for x in g] for _, g in t[b]], f"{dil} {b}")
                bag = lambda k: [re.findall(r'href="([^"]+)"', str(g)) for _, g in k[b]]
                self.assertEqual(bag(m), bag(t), f"{dil} {b} bağlantı")
                self.assertEqual([re.findall(r"\b12\b", str(g)) for _, g in m[b]], [re.findall(r"\b12\b", str(g)) for _, g in t[b]], dil)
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
            return re.findall(r"'([^']*)'", re.search(rf"get {anahtar} => _\((.*?)\);", kaynak, re.S)[1])
        for i, dil in enumerate(self.U.METIN):   # uygulamadaki dil sırasıyla aynı
            m = self.U.METIN[dil]
            self.assertEqual(m["gizlilik"], ad("gizlilik")[i])
            self.assertEqual(m["kosullar"], ad("kosullar")[i])
            for dugme in self.DUGMELER:
                self.assertIn(ad(dugme)[i], str(m["p"]) + str(m["ozellik"]), f"{dil} {dugme}")
        ayar = "".join((lib / f).read_text() for f in self.BAGLANTI)
        self.assertIn(f"{S.ALAN}/{self.U.KOD}", ayar)
        self.assertIn(S.POSTA, ayar)


class Gradika(Ortak, unittest.TestCase):
    U, KLASOR, DUGMELER = gradika, "kagit_okuma", ["ayarlar"]


class Eda(Ortak, unittest.TestCase):
    U, KLASOR, DUGMELER = eda, "kaza_defteri", ["ayarlar", "yedekAl", "yedekYukle", "hepsiniSil", "birGunluk"]

    def test_kaydedilmeyen_gercekten_kaydedilmiyor(self):
        """Sayfa «doğum tarihin ve âdet günlerin kaydedilmez» diyor; deftere yazılan alanlarda bunlar olmamalı."""
        kok = APPS / "kaza_defteri/paketler/defter/lib/src"
        if not kok.exists():
            self.skipTest("uygulama kaynağı yok")
        for f in ("defter.dart", "depo.dart"):
            self.assertIsNone(re.search(r"dogum|dusum|BorcGirdisi", (kok / f).read_text(), re.I), f)


class Ebato(Ortak, unittest.TestCase):
    U, KLASOR, BAGLANTI = ebato, "foto_olcu", ["baglanti.dart"]
    DUGMELER = ["ayarlar", "yedekAl", "yedekYukle", "silinenler", "cek", "pdfGonder"]

    def test_soylenen_davranis_kodda(self):
        """Sayfa «30 gün», «3 iş», «buluta girmez», «internet yok» diyor; dördü de kodda durmalı."""
        kok = APPS / "foto_olcu"
        if not kok.exists():
            self.skipTest("uygulama kaynağı yok")
        oku = lambda y: (kok / y).read_text()
        self.assertIn("silinenSaklama = Duration(days: 30)", oku("paketler/is_defteri/lib/src/depo.dart"))
        self.assertRegex("".join(p.read_text() for p in (kok / "paketler/is_defteri/lib").rglob("*.dart")), r"int ucretsizIs = 3;")
        self.assertIn("isExcludedFromBackup = true", oku("uygulama/ios/Runner/AppDelegate.swift"))
        self.assertIn('<exclude domain="root"', oku("uygulama/android/app/src/main/res/xml/veri_tasima.xml"))
        self.assertRegex(oku("uygulama/android/app/src/main/AndroidManifest.xml"), r'INTERNET" tools:node="remove"')


if __name__ == "__main__":
    unittest.main()
