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
        for ad in ("kpss", "ales", "dgs"):
            h = (Y / ad / "index.html").read_text(encoding="utf-8")
            self.assertIn(f"g={ad}&r=", h)
            self.assertIn(f"/{ad}/", h)
        self.assertIn("ct=ig_rozet&mt=8", (Y / "rozet" / "index.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
