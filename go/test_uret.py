"""go/uret.py testleri (ATIF-1/2, 01.12) — kırmızı örnek: eski sürümde App Store adresi kampanya etiketsizdi, kpss/ales/dgs sayfası yoktu."""
import importlib.util, pathlib, unittest

Y = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location("uret", Y / "uret.py"); u = importlib.util.module_from_spec(s); s.loader.exec_module(u)


class T(unittest.TestCase):
    def test_paylasim_onizlemesi(self):
        """HD-1120: paylaşılan go adresi başlık ve depoda duran bir görselle görünür; sayfa yine aranmaz."""
        import re
        for ad, d in u.GO.items():
            s = (Y / ad / "index.html").read_text(encoding="utf-8")
            self.assertIn('content="noindex"', s, ad)
            self.assertEqual(s.count('property="og:title"'), 1, ad)
            g = re.search(r'property="og:image" content="https://idldynamics\.com/([^"]+)"', s)
            if ad != "approva":  # Approva'nın paylaşım görseli yok
                self.assertTrue(g and (Y.parent / g.group(1)).exists(), ad)
        for ad in ("kpss", "ales", "dgs", "lgs", "yks", "yds", "rozet", "sinavkocu", "yoklama", "attendance", "wordbase", "wordbase-tr", "wordbase-fi"):
            self.assertIn('property="og:description"', (Y / ad / "index.html").read_text(encoding="utf-8"), ad)

    def test_apple_kampanya(self):
        a = "https://apps.apple.com/app/id1"
        self.assertEqual(u.apple_adres(a, "ig_rozet", ""), a + "?ct=ig_rozet&mt=8")
        self.assertEqual(u.PT, "128506614")   # kurucu 28.12: App Store kampanya kodu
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
        # Approva yalnız Android: 31.12 ölçümü, Play sayfası girişsiz açılıyor
        self.assertIn("details?id=com.idldynamics.closedtest&", h["approva"]); self.assertNotIn("apps.apple.com", h["approva"])

    def _ac(self, ad, sorgu="", ua="iPhone", gun="2026-12-16", ref=""):
        """Sayfanın betiğini gerçekten çalıştırır (node); dönen: (gidilen adres, sayım adresi)."""
        import json, re, subprocess
        js = re.search(r"<script>(.*)</script>", (Y / ad / "index.html").read_text(encoding="utf-8"), re.S).group(1)
        on = ("var G='',S='';var location={search:%s,replace:function(x){G=x}};var document={referrer:%s};"
              "Object.defineProperty(globalThis,'navigator',{value:{userAgent:%s,platform:'',maxTouchPoints:0,sendBeacon:function(u){S=u;return true}},configurable:true});"
              "var _D=Date;Date=class extends _D{constructor(){super(%s)}};" % (json.dumps(sorgu), json.dumps(ref), json.dumps(ua), json.dumps(gun + "T12:00:00Z")))
        return json.loads(subprocess.run(["node", "-e", on + js + ";console.log(JSON.stringify([G,S]))"], capture_output=True, text=True, check=True).stdout)

    def test_kitle_sayfasi(self):
        """16.12 SIRA 27: 144 özel sayfa onaylıydı, hiçbir gönderi bağlantısı onlara gitmiyordu."""
        for ad, (v, b, k) in u.KITLE.items():
            for kk, pp in k.items():
                g, s = self._ac(ad, f"?k={kk}")
                self.assertEqual(g.partition("&mt=8")[2], f"&ppid={pp}" if pp else "", f"{ad}-{kk}"); self.assertIn(f"?g={ad}-{kk}&", s)
                self.assertLessEqual(len(f"{ad}-{kk}"), 40)   # sosyal/sunucu/tiklama.py GECERLI_AD
            g, s = self._ac(ad)
            self.assertEqual("ppid=" + k[v] in g if v else "ppid" not in g, True, ad); self.assertIn(f"?g={ad}&", s)
            self.assertEqual(g, self._ac(ad, "?k=constructor")[0], ad)   # tanınmayan ek → varsayılan
        self.assertNotIn("ppid", self._ac("rozet", gun="2026-12-28")[0])        # sınav geçince normal sayfa
        self.assertIn("ppid", self._ac("rozet", "?k=temel", gun="2027-03-01")[0])

    def test_ders_daveti_ogrenciye_normal_sayfa(self):
        """27.12: Yoklama ders daveti öğrenciye gider; iPhone'da öğretmen sayfası (ppid) açılmaz, dokunuş «davet» diye sayılır."""
        for ad in ("yoklama", "attendance"):
            g, s = self._ac(ad, "?k=ogrenci&r=davet")
            self.assertEqual(g, f"https://apps.apple.com/app/id6760389433?pt={u.PT}&ct=davet_{ad}&mt=8")
            self.assertTrue(s.endswith(f"?g={ad}-ogrenci&r=p%3Adavet"), s)
            self.assertIn("utm_source%3Ddavet%26", self._ac(ad, "?k=ogrenci&r=davet", ua="Android")[0])
            self.assertIn("ppid=", self._ac(ad)[0])   # öğretmen gönderileri değişmez

    def test_kaynak_magaza_etiketine_gecer(self):
        """24.12: sitedeki soru sayfasından gelen tıklama mağazada Instagram sayılıyor, sayacımızda da kaynağı kayboluyordu."""
        site = "https://idldynamics.com/soru/kpss/x/"
        for ref in ("", site, "https://www.idldynamics.com/"):
            g, s = self._ac("kpss", "?r=soru", ref=ref)
            self.assertIn(f"?pt={u.PT}&ct=soru_kpss&mt=8&ppid=", g); self.assertTrue(s.endswith("?g=kpss&r=p%3Asoru"), s)
        g, _ = self._ac("kpss", "?r=soru", ua="Android", ref=site)
        self.assertTrue(g.endswith("id=com.idldynamics.kpss&referrer=utm_source%3Dsoru%26utm_medium%3Dgo%26utm_campaign%3Dsoru_kpss"), g)
        self.assertIn("ct=site_kpss&", self._ac("kpss", ref=site)[0])           # sitedeki kaynaksız bağlantı
        for ad, v in u.GO.items():
            if v[2]:
                for ref in ("", "https://l.instagram.com/"):                    # profil bağlantısı eskisi gibi
                    self.assertIn(f"?pt={u.PT}&ct={v[5]}&mt=8", self._ac(ad, ref=ref)[0], ad)
            if v[3]:
                self.assertTrue(self._ac(ad, ua="Android")[0].endswith(f"utm_source%3Dinstagram%26utm_medium%3Dsocial%26utm_campaign%3D{v[5]}"), ad)
                self.assertIn("details?id=" + v[3] + "&referrer=utm_source%3Dsoru%26", self._ac(ad, "?r=soru", ua="Android")[0], ad)
        g, _ = self._ac("kpss", "?r=" + "A%26x%3D1'<b>" + "z" * 60)              # yabancı işaret giremez, Apple sınırı 30
        import re
        self.assertRegex(re.search(r"ct=([^&]*)&", g).group(1), r"^[a-z0-9_-]{1,30}$")
        self.assertTrue(self._ac("kpss", "?r=ozel", ref="https://web.telegram.org/")[1].endswith("r=web.telegram.org"))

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
