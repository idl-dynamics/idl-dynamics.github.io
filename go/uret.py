#!/usr/bin/env python3
"""Sosyal profil bağlantıları: idldynamics.com/go/<ad>/ → cihaza göre TEK ADIMDA mağaza.
iOS → App Store · Android → Google Play (kaynak etiketi referrer'da) · masaüstü → uygulamanın tanıtım sayfası.
Play'de yayında olmayan uygulamada (ANDROID=None) Android sayfada kalır ve "yakında" notunu görür.
Değişince: python3 go/uret.py → commit.
Tıklama işareti: hub.idldynamics.com/sosyal-medya/t.txt (Oracle Caddy hub.log) → sosyal/sunucu/tiklama.py günlük özet."""
from pathlib import Path
import html
import json
import os
import re

D = Path(__file__).resolve().parent
# ad: (başlık, dil, ios, android paketi|None, masaüstü, kaynak, "yakında" notu)
GO = {
    "sinavkocu": ("Sınav Koçu", "tr", "https://apps.apple.com/app/id6795812576", "com.idldynamics.sinavkocu", "/sinavkocu/", "ig_sk", ""),
    "lulusin": ("Lulusin", "id", "https://apps.apple.com/app/id6808125443", "com.lulusin.app", "/lulusin/", "ig_lulusin", ""),
    "wordbase": ("WordBase", "en", "https://apps.apple.com/app/id6781988415", "com.idldynamics.wordbase", "/wordbase/?l=en&k=ig_wb_en", "ig_wb_en", ""),
    "wordbase-tr": ("WordBase", "tr", "https://apps.apple.com/app/id6781988415", "com.idldynamics.wordbase", "/wordbase/?l=tr&k=ig_wb_tr", "ig_wb_tr", ""),
    "wordbase-fi": ("WordBase", "fi", "https://apps.apple.com/app/id6781988415", "com.idldynamics.wordbase", "/wordbase/?l=fi&k=ig_wb_fi", "ig_wb_fi", ""),
    "attendance": ("IDL Attendance", "en", "https://apps.apple.com/app/id6760389433", "com.idldynamics.attendance", "/attendance/", "ig_at_en", ""),
    "yoklama": ("IDL Attendance", "tr", "https://apps.apple.com/app/id6760389433", "com.idldynamics.attendance", "/attendance/", "ig_at_tr", ""),
    "rozet": ("Rozet", "tr", "https://apps.apple.com/app/id6824834147", "com.idldynamics.rozet", "/rozet/", "ig_rozet", ""),  # Play üretimde (11.11)
    # Sınav ailesi (15.12): None = o mağazada yayında değil → tanıtım sayfasına gider. Yayına çıkınca doldur; tanıtım rozetleri de buradan (uret_tanitim.py)
    "kpss": ("KPSS Sınav Koçu", "tr", "https://apps.apple.com/app/id6829633900", "com.idldynamics.kpss", "/kpss/", "ig_kpss", ""),
    "ales": ("ALES Sınav Koçu", "tr", "https://apps.apple.com/app/id6832862100", "com.idldynamics.ales", "/ales/", "ig_ales", ""),
    "dgs": ("DGS Sınav Koçu", "tr", "https://apps.apple.com/app/id6835034959", "com.idldynamics.dgs", "/dgs/", "ig_dgs", ""),
    "lgs": ("LGS Sınav Koçu", "tr", None, "com.idldynamics.lgs", "/lgs/", "ig_lgs", ""),  # App Store id6837679523 incelemede
    "yks": ("YKS Sınav Koçu", "tr", "https://apps.apple.com/app/id6840903284", "com.idldynamics.yks", "/yks/", "ig_yks", ""),  # 22.12: iki mağazada yayında (ölçüldü)
    "yds": ("YDS Sınav Koçu", "tr", "https://apps.apple.com/app/id6840905414", "com.idldynamics.yds", "/yds/", "ig_yds", ""),  # 23.12: iki mağazada da yayında (site_magaza.py)
    "approva": ("Approva", "en", None, "com.idldynamics.closedtest", "/approva/", "ig_approva", ""),  # yalnız Android · 31.12: Play'de herkese açık (site_magaza.py)
    "mathdoku": ("MathDoku X", "en", "https://apps.apple.com/app/id6759137802", "com.idldynamics.mathdoku", "/mathdoku/", "ig_md", ""),
}
# KİTLE SAYFALARI (K: magaza_buyume SIRA 27, 16.12): App Store özel ürün sayfaları (ppid). Gönderi adresi go/<ad>/?k=<kitle>;
# k yoksa ya da tanınmıyorsa varsayılan kitle (bitiş günü geçtiyse normal sayfa) açılır. Yalnız iPhone/iPad; Android ve masaüstü değişmez.
# ad: (varsayılan kitle|"", son gün HARİÇ "YYYY-AA-GG"|"", {kitle: ppid}) — ppid listesi: sirket/magaza_buyume/sosyal_cpp_oku.py
# ppid boş ("") → o kitleye normal mağaza sayfası (Yoklama ders daveti öğrenciye gider: ?k=ogrenci&r=davet).
KITLE = {
    "sinavkocu": ("final", "2027-01-18", {"final": "74fbd5a9-9023-428a-8796-d7162d8cbcfa", "vize": "f5538d4b-25d1-4cc0-9661-5f4a821c6534", "auzef": "40716792-749d-4923-80c8-fd5a1bb919e9", "aof": "1548e08b-1dea-4a05-a29b-0cbd1aeb078d", "ataaof": "72f89045-3a8f-4119-8b2e-f82704cbda9e"}),
    "lulusin": ("uas", "2027-01-22", {"uas": "eff0545c-8a7c-48bb-9368-72b616ff1167", "soal": "db2331f4-aeab-4cd2-8830-47b1d06acc11", "bmp": "7c3d9810-46f2-4691-87d6-6c2431f95449"}),
    "wordbase": ("oyun", "", {"oyun": "9ec665e3-4b68-477c-bcb5-b1e0f15690cb"}),
    "wordbase-tr": ("oyun", "", {"oyun": "2afa8c49-a34f-4fc4-9954-4802e81146b0"}),
    "wordbase-fi": ("oyun", "", {"oyun": "99db6c7d-c3c1-4595-8f3f-5d8dc816b272"}),
    "attendance": ("egitmen", "", {"egitmen": "39628be2-ed20-44a1-b930-548e240bfb61", "ogrenci": ""}),
    "yoklama": ("egitmen", "", {"egitmen": "6abe5fdf-5371-41fd-9f6f-fe15fe3422b2", "ogrenci": ""}),
    "rozet": ("deneme", "2026-12-28", {"deneme": "3e5ebb02-a9d8-4d46-94ac-93b899ee4901", "temel": "c6ebaac2-0965-4e08-9ee0-86cb023278e9", "silahli": "bf2eacbc-6500-41c5-944f-52ffddbadcc8", "yenileme": "eb728c00-39ee-4ac0-8f57-f2a61da29b10", "silah": "12c4dd63-ee7a-4e2d-b11d-aba03268bff4"}),
    "kpss": ("gygk", "", {"gygk": "242c0ba6-51f5-40b3-8004-785982460cc8", "lisans": "62f59ae1-486d-42aa-8c2d-58730270b729", "onlisans": "d98d28f8-cf32-4589-8169-2892bd00a77d", "ortaogretim": "e8249eaa-5e22-480e-8c72-aacbcc85b3ec", "deneme": "bb14e9e0-0fdf-4c49-9a84-83cbfff36c45", "guncel": "623dc539-efda-4c57-b4fe-d31ece1f1a04"}),
    "ales": ("", "", {"sayisal": "e3e6d698-6a22-49fa-b0b8-e2fb5fa3c777", "sozel": "575a78b1-d9e2-4844-8a55-13bfe57814af", "mantik": "30a97981-290d-4132-b17f-7d8b121580bb", "deneme": "a64273ef-7e73-40b6-a10c-b1f4db10970c"}),
    "dgs": ("cozumlu", "", {"cozumlu": "dcc5d479-7bc0-4d92-910d-c8cfa8d3973b", "sayisal": "81eb3742-62c8-4ce3-9aca-f54d4f7e2301", "sozel": "7f948516-818a-464f-8eae-09374df0d23d", "mantik": "2dc9b9ec-000b-4e86-91a1-1f33c5f99788", "deneme": "1eeb5b36-3fec-4406-b1c5-95dbec67f1bc"}),
    "mathdoku": ("hesap", "", {"hesap": "cd679a2e-f4b7-45ae-ae71-c85d5e8c2c2d"}),
}
YAZI = {"tr": ("Mağazaya yönlendiriliyorsun…", "App Store", "Google Play"),
        "en": ("Taking you to the store…", "App Store", "Google Play"),
        "fi": ("Siirrytään kauppaan…", "App Store", "Google Play"),
        "id": ("Membuka toko aplikasi…", "App Store", "Google Play")}

PT = os.environ.get("APPLE_PT", "128506614")  # ATIF-1: ASC › Analytics › Kampanya bağlantısı jetonu (gizli değil); boşsa pt eklenmez


def apple_adres(ios: str, kaynak: str, pt: str = PT) -> str:
    """ATIF-1: App Store adresine ct=<kaynak>&mt=8 (+pt) → ASC'de kampanyaya göre indirme. ios boşsa boş."""
    if not ios:
        return ""
    return ios + "?" + (f"pt={pt}&" if pt else "") + f"ct={kaynak}&mt=8"


ONIZLEME = {"yoklama": "attendance", "wordbase-tr": "wordbase", "wordbase-fi": "wordbase"}  # görseli başka adla duran bağlantılar

# Tanıtım sayfası yalnız İngilizce olan bağlantıların kendi dilindeki kart açıklaması (27.12: bu üçü açıklamasız çıkıyordu)
OZET = {"yoklama": "Öğretmenler ve akademisyenler için yoklama: QR, konum ya da tek dokunuşla alınır, kayıtlar tek yerde durur. Duyuru ve mesajlaşma da içinde.",
        "wordbase-tr": "WordBase: 22 sözlüklü, çok oyunculu kelime oyunu. Arkadaşlarınla, botlarla ve liglerde oyna. App Store ve Google Play'de ücretsiz.",
        "wordbase-fi": "WordBase: moninpelattava sanapeli, jossa on 22 sanakirjaa. Pelaa ystäviä ja botteja vastaan sekä liigoissa. Ilmainen App Storessa ja Google Playssa."}


def onizleme(ad: str, baslik: str, dil: str, masa: str, kok: Path = D.parent) -> str:
    """HD-1120: uygulamalardaki «Uygulamayı paylaş» bu adresi gönderir; WhatsApp/Telegram betik çalıştırmaz, kartı buradan okur.
    Açıklama tanıtım sayfasından, yalnız dili aynıysa alınır (ikinci bir metin kopyası tutulmaz). Görsel yoksa görselsiz."""
    etiket = [("og:type", "website"), ("og:title", baslik), ("og:url", f"https://idldynamics.com/go/{ad}/")]
    tanitim = kok / masa.split("?")[0].strip("/") / "index.html"
    t = tanitim.read_text(encoding="utf-8") if tanitim.exists() else ""
    ozet = re.search(r'<meta name="description" content="([^"]*)"', t)
    if ozet and re.search(rf'<html[^>]*\blang="{dil}"', t):
        etiket.append(("og:description", html.unescape(ozet.group(1))))
    elif ad in OZET:
        etiket.append(("og:description", OZET[ad]))
    gorsel = ONIZLEME.get(ad, ad)
    if (kok / "paylasim" / f"{gorsel}.jpg").exists():
        etiket += [("og:image", f"https://idldynamics.com/paylasim/{gorsel}.jpg"), ("og:image:width", "1200"), ("og:image:height", "675")]
    return ("".join(f'<meta property="{k}" content="{html.escape(v)}">' for k, v in etiket)
            + '<meta name="twitter:card" content="summary_large_image">')


for ad, (baslik, dil, ios, paket, masa, kaynak, yakinda) in GO.items():
    play = (f"https://play.google.com/store/apps/details?id={paket}&referrer=utm_source%3Dinstagram%26utm_medium%3Dsocial%26utm_campaign%3D{kaynak}"
            if paket else "")
    y = YAZI[dil]
    ios = apple_adres(ios, kaynak)
    kitle = KITLE.get(ad, ("", "", {})) if ios else ("", "", {})
    dugme = (f'<a href="{html.escape(ios)}">{y[1]}</a>' if ios else "") + (f'<a href="{html.escape(play)}">{y[2]}</a>' if play else "")
    ppidli = "P&&K[P]" if "" in kitle[2].values() else "P"
    not_ = f"<p>{html.escape(yakinda)}</p>" if yakinda else ""
    sayfa = f"""<!doctype html>
<html lang="{dil}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>{html.escape(baslik)}</title>
{onizleme(ad, baslik, dil, masa)}
<style>body{{margin:0;min-height:100svh;display:grid;place-items:center;font:16px/1.5 system-ui,sans-serif;background:#0f1220;color:#eef}}
main{{text-align:center;padding:24px}}a{{display:block;margin:10px auto;padding:12px 20px;max-width:240px;border-radius:12px;background:#4b5cff;color:#fff;text-decoration:none;font-weight:600}}</style>
</head><body><main><h1>{html.escape(baslik)}</h1><p>{y[0]}</p>{dugme}{not_}</main>
<script>
// location.replace: geçmişe kayıt bırakmaz, mağazadan geri dönen bu sayfaya düşmez.
// Tıklama sayımı (SOS7): çerezsiz işaret, yalnız bağlantı adı + yönlendiren ALAN ADI; IP/kimlik tutulmaz (sosyal/sunucu/tiklama.py).
var K={json.dumps(kitle[2])},V={json.dumps(kitle[0])},B={json.dumps(kitle[1])},k="",istenen="";
try{{istenen=(new URLSearchParams(location.search).get("k")||"").toLowerCase();}}catch(e){{}}
if(Object.prototype.hasOwnProperty.call(K,istenen))k=istenen;
var P=k||(V&&(!B||new Date().toISOString().slice(0,10)<B)?V:"");
// Kaynak: ?r=<kaynak> (yalnız [a-z0-9_-], ≤30). Kendi sitemizden gelen tıklama r taşımıyorsa «site» sayılır.
var R="",Y="";
try{{R=(new URLSearchParams(location.search).get("r")||"").toLowerCase().replace(/[^a-z0-9_-]/g,"").slice(0,30);}}catch(e){{}}
try{{Y=document.referrer?new URL(document.referrer).hostname:"";}}catch(e){{}}
if(/(^|\\.)idldynamics\\.com$/.test(Y)){{Y="";R=R||"site";}}
// Mağaza etiketi: kaynak biliniyorsa Instagram etiketinin yerine geçer (App Store ct en çok 30 karakter).
function E(a){{if(!R)return a;var c=(R+"_{ad}").slice(0,30);return a.replace(/([?&]ct=)[^&]*/,"$1"+c).replace(/utm_source%3D.*$/,"utm_source%3D"+R+"%26utm_medium%3Dgo%26utm_campaign%3D"+c);}}
try{{document.querySelectorAll("main a").forEach(function(a){{a.href=E(a.href);}});}}catch(e){{}}
(function(){{try{{var r=Y||(R?"p:"+R:"");   // yönlendiren yoksa «p:» önekli kaynak (sosyal/sunucu/tiklama.py)
var u="https://hub.idldynamics.com/sosyal-medya/t.txt?g={ad}"+(k?"-"+k:"")+"&r="+encodeURIComponent(r);
if(!(navigator.sendBeacon&&navigator.sendBeacon(u)))fetch(u,{{mode:"no-cors",keepalive:true,credentials:"omit"}});}}catch(e){{}}}})();
(function(){{var ua=navigator.userAgent||"";
var ios=/iPad|iPhone|iPod/.test(ua)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1);
var android=/android/i.test(ua);var play={play!r};
if(ios&&{ios!r})location.replace(E({ios!r})+({ppidli}?"&ppid="+K[P]:""));else if(android&&!{play!r})location.replace({masa!r});else if(android){{if(play)location.replace(E(play));}}else location.replace({masa!r});}})();
</script></body></html>
"""
    (D / ad).mkdir(exist_ok=True)
    (D / ad / "index.html").write_text(sayfa, encoding="utf-8")
print("✓", ", ".join(GO))
