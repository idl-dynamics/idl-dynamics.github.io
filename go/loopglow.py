#!/usr/bin/env python3
"""Loopglow sayfaları: loopglow/<dil>/{index,privacy,terms}.html + loopglow/index.html.

Uygulama Ayarlar ve satın alma ekranından bu adresleri açar (yorunge/uygulama/lib/baglanti.dart). Metin uygulamanın koddan
okunan davranışını anlatır (yorunge/docs/guvenlik/VERI_VE_IZINLER.md); davranış değişince önce burası değişir.
  python3 go/loopglow.py [--denetle]"""
import sys

import reklam_metni as R
import uygulama_sayfa as S
from uygulama_sayfa import E, M

AD, KOD, RENK, TARIH = "Loopglow", "loopglow", ("#B4491F", "#FFB454"), "2026-12-28"

METIN = {
    "tr": {
        "ad": "Türkçe", "tarih": "Son güncelleme: 28 Aralık 2026",
        "baslik": "Topu yavaşlat, ışıkları topla",
        "slogan": "Top yolunda kendi gider. Ekrana basılı tutunca yavaşlar, bırakınca hızlanır. Dikenlere çarpmadan bütün ışıkları topla.",
        "ozellik": [("Tek parmak", "Bütün oyun basılı tutup bırakmaktan ibaret."),
                    ("Kısa bölümler", "Çarparsan aynı bölüm hemen baştan başlar; bekleme ve can yok."),
                    ("Günün parkuru", "Her gün herkese aynı parkur çıkar. Sonucunu istersen resim olarak paylaşırsın."),
                    ("İnternetsiz de oynanır", "Bölümler ve günün parkuru telefonunda hazırlanır.")],
        "yakinda": "iPhone ve Android sürümü hazırlanıyor.",
        "gizlilik": "Gizlilik", "kosullar": "Kullanım koşulları", "kisaca": "Kısaca",
        "ozet": ["Hesap açmazsın. Satın almadıysan reklam görürsün; ilgine göre reklam yalnız sen seçersen gösterilir.",
                 "Bölümlerin ve sürelerin telefonunda kalır; biz göremeyiz.",
                 "Sonuç resmini yalnız sen paylaşırsın."],
        "p": [("Biz kimiz", ["Loopglow'u IDL Dynamics geliştirir. İletişim: " + M]),
              ("Telefonunda tutulanlar", ["Şunlar yalnız telefonunda saklanır:", ["açtığın bölümler, yıldızların ve en iyi sürelerin", "günün parkurundaki sonuçların", "ayarların"], "Bunlar bize gelmez, biz göremeyiz."]),
              ("Bilgi ne zaman telefondan çıkar", ["Sonucunu paylaştığında resim, seçtiğin kişiye ya da uygulamaya gider. Resimde parkurun numarası ve senin sonucun yazar.",
                "Bize e-posta yazarsan adresin, mesajın, uygulama sürümün ve telefonunun türü bize ulaşır. Bunları yalnız yanıt vermek için kullanırız, en çok 12 ay saklarız. E-postalarımız Google'ın Gmail hizmetinde durur."]),
              R.alim("tr"),
              R.reklam("tr", "Bölümlerin ve sürelerin", True),
              ("Topladığımız veri", ["Uygulama bize veri göndermez. Telefon ayarlarında izin verdiysen Apple ve Google bize kimliğini göstermeyen çökme ve kullanım istatistikleri verebilir."]),
              ("Saklama ve silme", ["Uygulamayı kaldırırsan ilerlemen telefonundan silinir. Telefonunun iCloud ya da Google yedeği açıksa ilerlemen o yedekte bulunabilir; yedeği telefon ayarlarından sen yönetirsin. Bizde kopyası yok."]),
              ("Hakların", ["Bize yazdığın e-postaları görmeyi, düzeltmeyi ya da silmeyi " + M + " adresinden isteyebilirsin; 6698 sayılı Kanun'un (KVKK) 11. maddesindeki hakların geçerlidir, en geç 30 gün içinde ücretsiz yanıtlarız."]),
              ("Çocuklar", ["Loopglow 16 yaş ve üstü için hazırlandı; çocuklara yönelik değildir."]),
              ("Değişiklikler", ["Uygulamanın veriyle ilişkisi değişirse bu sayfayı ve yukarıdaki tarihi güncelleriz."])],
        "t": [("Uygulama", ["Loopglow tek parmakla oynanan bir oyundur. IDL Dynamics sunar. Kullanarak bu koşulları kabul edersin."]),
              ("İlerlemen", ["İlerlemen telefonunda durur; bizde kopyası yok. Telefon kaybolur ya da uygulama kaldırılırsa biz geri getiremeyiz."]),
              ("Kullanım", ["Oyunu istediğin kadar oynayabilir, görüntülerini ve videolarını paylaşabilirsin. Oyunu kopyalayıp satamazsın."]),
              ("Fiyat", ["Bütün bölümler ve günün parkuru ücretsizdir; reklam gösterilir. İstersen bir kez ödeyip reklamları kaldırırsın; abonelik değildir. Fiyatı satın almadan önce uygulamada görürsün.", R.IADE["tr"]]),
              ("Sorumluluk", ["Uygulamanın çalışması için uğraşırız ama kesintisiz ya da hatasız olacağını garanti edemeyiz. Kanunun izin verdiği ölçüde dolaylı zararlardan sorumlu değiliz. Tüketici olarak yasal hakların saklıdır."]),
              ("App Store", ["Uygulamayı App Store'dan indirdiysen " + E("Apple'ın standart lisans sözleşmesi") + " de geçerlidir."]),
              ("Hukuk ve iletişim", ["Türkiye Cumhuriyeti hukuku uygulanır; yaşadığın ülkenin vazgeçilemez tüketici hakları saklıdır. Soruların için: " + M])],
    },
    "en": {
        "ad": "English", "tarih": "Last updated: 28 December 2026",
        "baslik": "Slow the ball, catch the lights",
        "slogan": "The ball follows its track by itself. Hold to slow it down, let go to speed up. Collect every light without hitting a spike.",
        "ozellik": [("One thumb", "Hold and let go. That is the whole game."),
                    ("Short levels", "If you crash, the level starts again right away. No lives, no waiting."),
                    ("Daily track", "Everyone gets the same track each day. You can share your result as a picture."),
                    ("Plays offline too", "The levels and the daily track are made on your phone.")],
        "yakinda": "The iPhone and Android versions are on the way.",
        "gizlilik": "Privacy", "kosullar": "Terms of use", "kisaca": "In short",
        "ozet": ["No account. If you haven’t bought it, you see ads; ads based on your interests appear only if you choose them.",
                 "Your levels and times stay on your phone; we can’t see them.",
                 "Only you share your result picture."],
        "p": [("Who we are", ["Loopglow is made by IDL Dynamics. Contact: " + M]),
              ("What stays on your phone", ["These are stored only on your phone:", ["the levels you have opened, your stars and best times", "your results on the daily track", "your settings"], "None of this is sent to us, and we can’t see it."]),
              ("When information leaves your phone", ["When you share a result, the picture goes to the person or app you pick. It shows the number of the track and your result.",
                "If you email us, we receive your address, your message, your app version and your type of phone. We use these only to reply and keep them for at most 12 months. Our email is held in Google’s Gmail service."]),
              R.alim("en"),
              R.reklam("en", "Your levels and times", True),
              ("What we collect", ["The app sends us no data. If you allowed it in your phone settings, Apple and Google may give us crash and usage statistics that don’t identify you."]),
              ("Keeping and deleting", ["Removing the app deletes your progress from the phone. If your phone’s iCloud or Google backup is on, that backup may include your progress; you manage it in your phone settings. We have no copy."]),
              ("Your rights", ["You can ask to see, correct, or delete the emails you’ve sent us at " + M + ". We reply free of charge within the time your local law sets. If you live in the EU or the UK, we handle your email because we have a legitimate interest in answering you; you can object, and you can complain to your data protection authority."]),
              ("Children", ["Loopglow is made for people aged 16 and over. It is not directed at children."]),
              ("Changes", ["If the way the app handles data changes, we’ll update this page and the date above."])],
        "t": [("The app", ["Loopglow is a game you play with one thumb. It is provided by IDL Dynamics. By using it you accept these terms."]),
              ("Your progress", ["Your progress is kept on your phone; we have no copy. If the phone is lost or the app is removed, we can’t bring it back."]),
              ("Using Loopglow", ["You may play as much as you like and share pictures and videos of the game. You may not copy and sell it."]),
              ("Price", ["All levels and the daily track are free, with ads. If you like, you pay once to remove the ads; it is not a subscription. The price is shown in the app before you buy.", R.IADE["en"]]),
              ("Liability", ["We work to keep the app running but can’t guarantee it will be uninterrupted or free of errors. To the extent the law allows, we are not liable for indirect losses. Your legal rights as a consumer are not affected."]),
              ("App Store", ["If you downloaded the app from the App Store, " + E("Apple’s standard licence agreement") + " also applies."]),
              ("Law and contact", ["The laws of the Republic of Türkiye apply, without affecting the mandatory consumer rights of the country where you live. Questions: " + M])],
    },
    "de": {
        "ad": "Deutsch", "tarih": "Zuletzt aktualisiert: 28. Dezember 2026",
        "baslik": "Kugel bremsen, Lichter sammeln",
        "slogan": "Die Kugel folgt ihrer Bahn von allein. Halten bremst sie, Loslassen macht sie schneller. Sammle alle Lichter, ohne einen Stachel zu berühren.",
        "ozellik": [("Ein Daumen", "Halten und loslassen, mehr brauchst du nicht."),
                    ("Kurze Level", "Nach einem Zusammenstoß beginnt das Level sofort von vorn. Keine Leben, keine Wartezeit."),
                    ("Tagesstrecke", "Jeden Tag bekommen alle dieselbe Strecke. Dein Ergebnis kannst du als Bild teilen."),
                    ("Geht auch offline", "Die Level und die Tagesstrecke entstehen auf deinem Telefon.")],
        "yakinda": "Die Versionen für iPhone und Android sind in Arbeit.",
        "gizlilik": "Datenschutz", "kosullar": "Nutzungsbedingungen", "kisaca": "Kurz gesagt",
        "ozet": ["Kein Konto. Ohne Kauf siehst du Werbung; Werbung nach deinen Interessen nur, wenn du sie wählst.",
                 "Deine Level und Zeiten bleiben auf deinem Telefon; wir können sie nicht sehen.",
                 "Dein Ergebnisbild teilst nur du selbst."],
        "p": [("Wer wir sind", ["Loopglow wird von IDL Dynamics entwickelt. Kontakt: " + M]),
              ("Was auf deinem Telefon bleibt", ["Nur auf deinem Telefon gespeichert sind:", ["deine geöffneten Level, Sterne und Bestzeiten", "deine Ergebnisse auf der Tagesstrecke", "deine Einstellungen"], "Nichts davon geht an uns, und wir können es nicht sehen."]),
              ("Wann Daten dein Telefon verlassen", ["Wenn du ein Ergebnis teilst, geht das Bild an die Person oder App, die du auswählst. Es zeigt die Nummer der Strecke und dein Ergebnis.",
                "Wenn du uns eine E-Mail schreibst, erhalten wir deine Adresse, deine Nachricht, deine App-Version und deinen Telefontyp. Wir nutzen das nur, um zu antworten, und bewahren es höchstens 12 Monate auf. Unsere E-Mails liegen beim Google-Dienst Gmail."]),
              ("Käufe", ["Die Zahlung läuft über Apple oder Google. Deine Kartendaten sehen wir nicht. Die App erfährt vom Store nur, ob dein Kauf gültig ist. Apple und Google geben uns Verkaufsberichte, in denen dein Name nicht steht."]),
              R.reklam("de", "Deine Level und Zeiten", True),
              ("Welche Daten wir erheben", ["Die App sendet uns keine Daten. Wenn du es in den Telefoneinstellungen erlaubt hast, können Apple und Google uns Absturz- und Nutzungsstatistiken geben, die dich nicht erkennbar machen."]),
              ("Speichern und Löschen", ["Wenn du die App entfernst, wird dein Spielstand vom Telefon gelöscht. Ist das iCloud- oder Google-Backup deines Telefons an, kann es deinen Spielstand enthalten; du verwaltest es in den Telefoneinstellungen. Wir haben keine Kopie."]),
              ("Deine Rechte", ["Unter " + M + " kannst du Auskunft über deine E-Mails an uns verlangen und sie berichtigen oder löschen lassen. Wir antworten kostenlos innerhalb der gesetzlichen Frist. Rechtsgrundlage ist unser berechtigtes Interesse, dir zu antworten (Art. 6 Abs. 1 Buchst. f DSGVO); du kannst widersprechen und dich bei deiner Datenschutzbehörde beschweren."]),
              ("Kinder", ["Loopglow ist für Personen ab 16 Jahren gedacht und richtet sich nicht an Kinder."]),
              ("Änderungen", ["Wenn sich der Umgang der App mit Daten ändert, aktualisieren wir diese Seite und das Datum oben."])],
        "t": [("Die App", ["Loopglow ist ein Spiel, das du mit einem Daumen spielst. Anbieter ist IDL Dynamics. Mit der Nutzung stimmst du diesen Bedingungen zu."]),
              ("Dein Spielstand", ["Dein Spielstand liegt auf deinem Telefon; wir haben keine Kopie. Geht das Telefon verloren oder wird die App entfernt, können wir ihn nicht wiederherstellen."]),
              ("Nutzung", ["Du darfst so viel spielen, wie du willst, und Bilder und Videos vom Spiel teilen. Du darfst das Spiel nicht kopieren und verkaufen."]),
              ("Preis", ["Alle Level und die Tagesstrecke sind kostenlos und mit Werbung. Wenn du magst, zahlst du einmal und die Werbung verschwindet; es ist kein Abo. Den Preis siehst du in der App, bevor du kaufst.",
                "Zahlung und Erstattung laufen über Apple oder Google; dafür gelten deren Bedingungen. Auf einem neuen Telefon mit demselben Store-Konto tippst du auf „Kauf wiederherstellen“."]),
              ("Haftung", ["Wir tun viel dafür, dass die App läuft, können aber nicht garantieren, dass sie ohne Unterbrechung oder Fehler funktioniert. Soweit das Gesetz es zulässt, haften wir nicht für mittelbare Schäden. Deine gesetzlichen Rechte als Verbraucher bleiben unberührt."]),
              ("App Store", ["Wenn du die App aus dem App Store geladen hast, gilt zusätzlich " + E("Apples Standard-Lizenzvertrag") + "."]),
              ("Recht und Kontakt", ["Es gilt das Recht der Republik Türkei; zwingende Verbraucherrechte des Landes, in dem du lebst, bleiben unberührt. Fragen: " + M])],
    },
}


if __name__ == "__main__":
    sys.exit(S.main(sys.modules[__name__]))
