#!/usr/bin/env python3
"""Tanıtım sayfaları (idldynamics.com/<ad>/): go bağlantılarının masaüstü hedefi. 15.12 kurucu: LGS/YKS/YDS/Approva eksikti,
KPSS/ALES/DGS mağazada yayında olduğu hâlde «yakında» yazıyordu.
Mağaza durumu TEK YERDE: go/uret.py GO sözlüğü (adres None = o mağazada yayında değil → rozet pasif).
Telefonu mağazaya OTOMATİK YÖNLENDİRME YOK (HD-1017): sayfa insana ve arama botuna aynı içeriği gösterir; tek adım mağaza = go/<ad>/.
Yayın günü: go/uret.py'de None'ı doldur → python3 go/uret.py && python3 go/uret_tanitim.py → commit.
Biçim (CSS) ales/index.html'in <style> bloğundan alınır; kpss/ales/dgs gövde metnine dokunulmaz, yalnız rozet bölümü yenilenir."""
import html
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
APPLE_ROZET = "https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/black/"
PLAY_ROZET = "https://play.google.com/intl/en_us/badges/static/images/badges/"
SINAV = [("Her soruda adım adım çözüm", "Sonuca nasıl ulaşıldığını sırayla görürsün."),
         ("Çeldirici açıklaması", "Seçtiğin şıkkın neden yanlış olduğunu öğrenirsin."),
         ("İkiz Soru", "Yanlış yaptığın sorunun aynı mantıkta bir benzeriyle hemen pratik yaparsın."),
         ("Reklam yok", "Çalışırken araya hiçbir şey girmez.")]
YENI = {
    "lgs": dict(dil="tr", ad="LGS Sınav Koçu", baslik="LGS Sınav Koçu — Altı Dersten LGS Hazırlık", logo="📘", kategori="EducationalApplication", os="iOS, Android",
                slogan="8. sınıfta LGS’ye her gün biraz.", tanim="LGS’nin altı dersinden özgün sorular, adım adım çözüm ve ilerleme takibi.",
                ozellik=[("Altı ders", "Türkçe, Matematik, Fen Bilimleri, İnkılap Tarihi, Din Kültürü ve İngilizce. Uygulama ekibinin yazdığı özgün sorular; çıkmış soru değildir.")] + SINAV,
                not_="LGS Sınav Koçu bağımsız bir çalışma uygulamasıdır; MEB veya herhangi bir kamu kurumu ile bağlantılı değildir."),
    "yks": dict(dil="tr", ad="YKS Sınav Koçu", baslik="YKS Sınav Koçu — Dokuz Dersten TYT Hazırlık", logo="🎓", kategori="EducationalApplication", os="iOS, Android",
                slogan="Üniversite yolunda TYT’ye her gün biraz.", tanim="TYT’nin dokuz dersinden özgün sorular, adım adım çözüm ve ilerleme takibi.",
                ozellik=[("Dokuz ders", "Türkçe, Matematik, Tarih, Coğrafya, Felsefe, Din Kültürü, Fizik, Kimya ve Biyoloji. Uygulama ekibinin yazdığı özgün sorular; çıkmış soru değildir.")] + SINAV,
                not_="YKS Sınav Koçu bağımsız bir çalışma uygulamasıdır; ÖSYM veya herhangi bir kamu kurumu ile bağlantılı değildir."),
    "yds": dict(dil="tr", ad="YDS Sınav Koçu", baslik="YDS Sınav Koçu — YDS ve YÖKDİL Hazırlık", logo="🌍", kategori="EducationalApplication", os="iOS, Android",
                slogan="YDS ve YÖKDİL için çözümlü İngilizce sorular.", tanim="YDS ve YÖKDİL için özgün İngilizce sorular, adım adım çözüm ve ilerleme takibi.",
                ozellik=[("YDS ve YÖKDİL", "Uygulama ekibinin yazdığı özgün İngilizce sorular; çıkmış soru değildir.")] + SINAV,
                not_="YDS Sınav Koçu bağımsız bir çalışma uygulamasıdır; ÖSYM veya herhangi bir kamu kurumu ile bağlantılı değildir."),
    "approva": dict(dil="en", ad="Approva", baslik="Approva — closed testing with other Android developers", logo="🧪", kategori="DeveloperApplication", os="Android",
                    slogan="Run your closed test with developers who really use your app.", tanim="Android developers test each other's apps in rounds, so a closed test has active testers every day.",
                    ozellik=[("Testing rounds", "You join a round of developers; everyone uses everyone's app."),
                             ("Daily progress", "See which of the 14 days count and which apps are waiting for you today."),
                             ("Real feedback", "Testers write feedback on your app during the round."),
                             ("Credits for testing", "Testing other apps earns the credits you use for your own round.")],
                    not_="Approva is an independent app. It is not affiliated with or endorsed by Google, and it does not guarantee production access."),
}
MEVCUT = ("kpss", "ales", "dgs")
YAZI = {"tr": dict(apple="App Store'dan indirin", play="Google Play'den alın", ay="tr-tr", py="tr_badge_web_generic.png", yok="yakında",
                   iki="Çok yakında App Store ve Google Play'de.", a="Çok yakında App Store'da.", p="Çok yakında Google Play'de.", gizlilik="Gizlilik", sil="Veri silme", kosul="Kullanım Koşulları"),
        "en": dict(apple="Download on the App Store", play="Get it on Google Play", ay="en-us", py="en_badge_web_generic.png", yok="coming soon",
                   iki="Coming soon.", a="Coming soon to the App Store.", p="Coming soon to Google Play.", gizlilik="Privacy", sil="Delete data", kosul="Terms")}


def rozetler(ios, paket, dil, apple_var=True):
    """Saf: mağaza rozetleri. Yayında olmayan pasif + «yakında»; uygulama o platformda hiç yoksa (apple_var=False) rozet basılmaz."""
    y, e = YAZI[dil], html.escape
    s = []
    if ios:
        ios = ios.split("?")[0] + "?pt=128506614&ct=site&mt=8"  # indirme kaynağı etiketi; yeniden üretimde düşüyordu (HD-1211)
        s.append(f'    <a class="rozet" id="ios" href="{e(ios)}"><img alt="{e(y["apple"])}" src="{APPLE_ROZET}{y["ay"]}"></a>')
    elif apple_var:
        s.append(f'    <span class="rozet pasif"><img alt="App Store ({y["yok"]})" src="{APPLE_ROZET}{y["ay"]}"></span>')
    if paket:
        s.append(f'    <a class="rozet" id="android" href="https://play.google.com/store/apps/details?id={paket}"><img alt="{e(y["play"])}" src="{PLAY_ROZET}{y["py"]}"></a>')
    else:
        s.append(f'    <span class="rozet pasif"><img alt="Google Play ({y["yok"]})" src="{PLAY_ROZET}{y["py"]}"></span>')
    eksik_a, eksik_p = apple_var and not ios, not paket
    n = y["iki"] if eksik_a and eksik_p else y["a"] if eksik_a else y["p"] if eksik_p else ""
    if n:
        s.append(f'    <p class="yakinda">{e(n)}</p>')
    return '  <div class="rozetler">\n' + "\n".join(s) + "\n  </div>\n"


def yeni_sayfa(ad, v, ios, paket, stil, kosul_var):
    e, y, u = html.escape, YAZI[v["dil"]], f"https://idldynamics.com/{ad}/"
    ld = json.dumps({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": v["baslik"], "operatingSystem": v["os"], "applicationCategory": v["kategori"],
                     "inLanguage": v["dil"], "description": v["tanim"], "url": u, "publisher": {"@type": "Organization", "name": "IDL Dynamics", "url": "https://idldynamics.com/"}}, ensure_ascii=False)
    oz = "\n".join(f"    <li><b>{e(b)}</b><span>{e(m)}</span></li>" for b, m in v["ozellik"])
    yasal = [(f"{ad}-privacy", y["gizlilik"])] + ([(f"{ad}-terms", y["kosul"])] if kosul_var else []) + [(f"account-deletion-{ad}", y["sil"])]
    baglar = " ·\n".join(f'    <a class="yasal" href="https://idldynamics.com/{p}.html">{e(t)}</a>' for p, t in yasal)
    return f"""<!doctype html>
<html lang="{v['dil']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(v['baslik'])}</title>
<meta name="description" content="{e(v['tanim'])}">
<meta property="og:title" content="{e(v['baslik'])}">
<meta property="og:description" content="{e(v['slogan'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{u}">
<meta name="twitter:card" content="summary">
<link rel="canonical" href="{u}">
{stil}
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div class="kutu">
  <div class="logo" aria-hidden="true">{v['logo']}</div>
  <h1>{e(v['ad'])}</h1>
  <p class="slogan">{e(v['slogan'])}</p>

  <ul class="ozellikler">
{oz}
  </ul>

{rozetler(ios, paket, v['dil'], 'iOS' in v['os'])}
  <p class="not">{e(v['not_'])}<br>
{baglar}
  </p>
</div>

</body>
</html>
"""


def rozet_yenile(s, ios, paket):
    """Saf: mevcut sayfada yalnız rozet bölümü (yinelenince aynı sonuç)."""
    s, n = re.subn(r'(?:  <!-- Mağazada yayında değil.*?-->\n)?  <div class="rozetler">.*?\n  </div>\n', lambda _: rozetler(ios, paket, "tr"), s, count=1, flags=re.S)
    assert n == 1, "rozet bölümü bulunamadı"
    return s


def main():
    sp = importlib.util.spec_from_file_location("uret", KOK / "go" / "uret.py")
    u = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(u)
    stil = re.search(r"<style>.*?</style>", (KOK / "ales" / "index.html").read_text(encoding="utf-8"), re.S)[0]
    stil = re.sub(r"\n\s*\.sss.*", "", stil)  # soru-cevap biçimi yalnız elle yazılmış sayfalarda
    for ad in MEVCUT:
        f = KOK / ad / "index.html"
        f.write_text(rozet_yenile(f.read_text(encoding="utf-8"), u.GO[ad][2], u.GO[ad][3]), encoding="utf-8")
    for ad, v in YENI.items():
        (KOK / ad).mkdir(exist_ok=True)
        (KOK / ad / "index.html").write_text(yeni_sayfa(ad, v, u.GO[ad][2], u.GO[ad][3], stil, (KOK / f"{ad}-terms.html").exists()), encoding="utf-8")
    for b in ("ic_baglanti.py", "paylasim.py"):  # uygulama bandı, iç bağlantı ve paylaşım etiketi her üretimde geri gelir (HD-1211)
        subprocess.run([sys.executable, str(KOK / "go" / b)], check=True)
    print("✓ tanıtım:", ", ".join((*MEVCUT, *YENI)))


if __name__ == "__main__":
    main()
