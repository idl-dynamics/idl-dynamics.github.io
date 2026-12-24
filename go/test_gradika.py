#!/usr/bin/env python3
"""Gradika sayfaları: beş dil aynı içerikte mi, uygulamadaki adlarla uyuyor mu, dosyalar üretilmiş mi."""
import re
import unittest

import gradika as G

UYGULAMA = G.KOK.parent / "applications/kagit_okuma/uygulama/lib"


class Gradika(unittest.TestCase):
    def test_diller_es(self):
        t = G.METIN["tr"]
        for dil, m in G.METIN.items():
            self.assertEqual(set(m), set(t), dil)
            for b in ("p", "t"):
                self.assertEqual([[type(x) for x in g] for _, g in m[b]], [[type(x) for x in g] for _, g in t[b]], f"{dil} {b}")
                bag = lambda k: [re.findall(r'href="([^"]+)"', str(g)) for _, g in k[b]]
                self.assertEqual(bag(m), bag(t), f"{dil} {b} bağlantı")
                self.assertEqual([re.findall(r"\b12\b", str(g)) for _, g in m[b]], [re.findall(r"\b12\b", str(g)) for _, g in t[b]], dil)
            self.assertEqual([len(m["ozet"]), len(m["ozellik"])], [3, 4], dil)

    def test_dosyalar_guncel(self):
        for yol, icerik in G.dosyalar().items():
            self.assertEqual((G.KOK / yol).read_text(), icerik, yol)
        s = (G.KOK / "sitemap.xml").read_text()
        self.assertEqual(G.sitemap(s), s)
        self.assertEqual(s.count("/gradika/"), 15)

    def test_ic_baglantilar(self):
        for yol, icerik in G.dosyalar().items():
            for b in re.findall(r'(?:href|src)="(/gradika/[^"]*)"', icerik):
                p = G.KOK / b.strip("/")
                self.assertTrue(p.is_file() or (p / "index.html").is_file() or p.with_suffix(".html").is_file(), f"{yol} → {b}")

    @unittest.skipUnless(UYGULAMA.exists(), "uygulama kaynağı yok")
    def test_uygulamayla_uyum(self):
        metin = (UYGULAMA / "metin/metin.dart").read_text()

        def ad(anahtar):
            return re.findall(r"'([^']*)'", re.search(rf"get {anahtar} => _\((.*?)\);", metin, re.S)[1])
        diller = list(G.METIN)   # tr, en, id, pt, vi — Dil sırasıyla aynı
        for i, dil in enumerate(diller):
            self.assertEqual(G.METIN[dil]["gizlilik"], ad("gizlilik")[i])
            self.assertEqual(G.METIN[dil]["kosullar"], ad("kosullar")[i])
            self.assertIn(ad("ayarlar")[i], str(G.METIN[dil]["p"][6]), dil)
        ayar = (UYGULAMA / "ekran/ayarlar.dart").read_text()
        self.assertIn(G.SITE, ayar)
        self.assertIn(G.POSTA, ayar)


if __name__ == "__main__":
    unittest.main()
