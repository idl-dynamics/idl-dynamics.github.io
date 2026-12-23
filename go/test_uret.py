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
            self.assertIn(f"t.txt?g={ad}\"", h)
            self.assertIn(f"/{ad}/", h)
        self.assertIn("ct=ig_rozet&mt=8", (Y / "rozet" / "index.html").read_text(encoding="utf-8"))

    def test_magaza_adresleri(self):
        """15.12: KPSS/ALES/DGS yayındayken adresleri None kalmıştı; yayında olmayana mağaza adresi yazılmaz."""
        h = {ad: (Y / ad / "index.html").read_text(encoding="utf-8") for ad in ("kpss", "ales", "dgs", "lgs", "yks", "yds", "approva")}
        for ad in ("kpss", "ales", "dgs", "yks"):  # 22.12: YKS iki mağazada yayında (iTunes lookup + Play 200 ölçüldü)
            self.assertIn("apps.apple.com/app/id", h[ad]); self.assertIn(f"id=com.idldynamics.{ad}&", h[ad])
        self.assertIn("apps.apple.com/app/id6840905414", h["yds"]); self.assertIn("details?id=com.idldynamics.yds", h["yds"])  # YDS: 23.12 ölçümü, Play'de yayında
        self.assertIn("id=com.idldynamics.lgs&", h["lgs"]); self.assertNotIn("apps.apple.com", h["lgs"])
        for ad in ("approva",):
            self.assertNotIn("apps.apple.com", h[ad]); self.assertNotIn("store/apps/details", h[ad])

    def _ac(self, ad, sorgu="", ua="iPhone", gun="2026-12-16"):
        """Sayfanın betiğini gerçekten çalıştırır (node); dönen: (gidilen adres, sayım adresi)."""
        import json, re, subprocess
        js = re.search(r"<script>(.*)</script>", (Y / ad / "index.html").read_text(encoding="utf-8"), re.S).group(1)
        on = ("var G='',S='';var location={search:%s,replace:function(x){G=x}};var document={referrer:''};"
              "Object.defineProperty(globalThis,'navigator',{value:{userAgent:%s,platform:'',maxTouchPoints:0,sendBeacon:function(u){S=u;return true}},configurable:true});"
              "var _D=Date;Date=class extends _D{constructor(){super(%s)}};" % (json.dumps(sorgu), json.dumps(ua), json.dumps(gun + "T12:00:00Z")))
        return json.loads(subprocess.run(["node", "-e", on + js + ";console.log(JSON.stringify([G,S]))"], capture_output=True, text=True, check=True).stdout)

    def test_kitle_sayfasi(self):
        """16.12 SIRA 27: 144 özel sayfa onaylıydı, hiçbir gönderi bağlantısı onlara gitmiyordu."""
        for ad, (v, b, k) in u.KITLE.items():
            for kk, pp in k.items():
                g, s = self._ac(ad, f"?k={kk}")
                self.assertIn(f"&mt=8&ppid={pp}", g); self.assertIn(f"?g={ad}-{kk}&", s)
                self.assertLessEqual(len(f"{ad}-{kk}"), 40)   # sosyal/sunucu/tiklama.py GECERLI_AD
            g, s = self._ac(ad)
            self.assertEqual("ppid=" + k[v] in g if v else "ppid" not in g, True, ad); self.assertIn(f"?g={ad}&", s)
            self.assertEqual(g, self._ac(ad, "?k=constructor")[0], ad)   # tanınmayan ek → varsayılan
        self.assertNotIn("ppid", self._ac("rozet", gun="2026-12-28")[0])        # sınav geçince normal sayfa
        self.assertIn("ppid", self._ac("rozet", "?k=temel", gun="2027-03-01")[0])

    def test_kitle_android_masaustu_degismez(self):
        for ad in u.KITLE:
            a = self._ac(ad, "?k=temel", ua="Android")[0]; m = self._ac(ad, ua="Mac")[0]
            self.assertTrue(a.startswith("https://play.google.com/"), ad); self.assertEqual(m, u.GO[ad][4])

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
