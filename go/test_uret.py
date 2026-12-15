"""go/uret.py testleri (ATIF-1/2, 01.12) — kırmızı örnek: eski sürümde App Store adresi kampanya etiketsizdi, kpss/ales/dgs sayfası yoktu."""
import importlib.util, pathlib, unittest

Y = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location("uret", Y / "uret.py"); u = importlib.util.module_from_spec(s); s.loader.exec_module(u)


class T(unittest.TestCase):
    def test_apple_kampanya(self):
        a = "https://apps.apple.com/app/id1"
        self.assertEqual(u.apple_adres(a, "ig_rozet", ""), a + "?ct=ig_rozet&mt=8")
        self.assertEqual(u.apple_adres(a, "ig_rozet", "123"), a + "?pt=123&ct=ig_rozet&mt=8")
        self.assertEqual(u.apple_adres("", "x", ""), "")

    def test_sinav_sayfalari(self):
        for ad in ("kpss", "ales", "dgs", "lgs", "yks", "yds", "approva"):
            h = (Y / ad / "index.html").read_text(encoding="utf-8")
            self.assertIn(f"g={ad}&r=", h)
            self.assertIn(f"/{ad}/", h)
        self.assertIn("ct=ig_rozet&mt=8", (Y / "rozet" / "index.html").read_text(encoding="utf-8"))

    def test_magaza_adresleri(self):
        """15.12: KPSS/ALES/DGS yayındayken adresleri None kalmıştı; yayında olmayana mağaza adresi yazılmaz."""
        h = {ad: (Y / ad / "index.html").read_text(encoding="utf-8") for ad in ("kpss", "ales", "dgs", "lgs", "yks", "yds", "approva")}
        for ad in ("kpss", "ales", "dgs"):
            self.assertIn("apps.apple.com/app/id", h[ad]); self.assertIn(f"id=com.idldynamics.{ad}&", h[ad])
        self.assertIn("id=com.idldynamics.lgs&", h["lgs"]); self.assertNotIn("apps.apple.com", h["lgs"])
        for ad in ("yks", "yds", "approva"):
            self.assertNotIn("apps.apple.com", h[ad]); self.assertNotIn("store/apps/details", h[ad])

    def test_masaustu_hedefi_var(self):
        """Go sayfasının gönderdiği tanıtım sayfası gerçekten var (404 olmaz)."""
        for ad, v in u.GO.items():
            self.assertTrue((Y.parent / v[4].split("?")[0].strip("/") / "index.html").exists(), ad)

    def test_tanitim_rozet(self):
        s = importlib.util.spec_from_file_location("tanitim", Y / "uret_tanitim.py"); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
        self.assertNotIn("yakinda", t.rozetler("https://a", "p", "tr"))
        self.assertIn("App Store&#x27;da.", t.rozetler(None, "p", "tr"))
        self.assertNotIn("App Store", t.rozetler(None, None, "en", apple_var=False))
        eski = '<body>\n  <!-- Mağazada yayında değil: x -->\n  <div class="rozetler">\n    <span></span>\n  </div>\n</body>'
        yeni = t.rozet_yenile(eski, "https://a", "p")
        self.assertNotIn("yayında değil", yeni); self.assertEqual(yeni, t.rozet_yenile(yeni, "https://a", "p"))


if __name__ == "__main__":
    unittest.main()
