#!/usr/bin/env python3
"""Buttonword sayfaları: buttonword/<dil>/{index,privacy,terms}.html + buttonword/index.html.

Uygulama Ayarlar ve satın alma ekranından bu adresleri açar (dugme/uygulama/lib/baglanti.dart). Metin uygulamanın koddan
okunan davranışını anlatır (dugme/docs/guvenlik/VERI_VE_IZINLER.md); davranış değişince önce burası değişir.
  python3 go/buttonword.py [--denetle]"""
import sys

import reklam_metni as R
import uygulama_sayfa as S
from uygulama_sayfa import E, M

AD, KOD, RENK, TARIH = "Buttonword", "buttonword", ("#8A5A00", "#F2B632"), "2026-12-28"

_L = 'https://creativecommons.org/licenses/by-sa/4.0/'
WIKI = {   # kelime listelerinin lisansı: atıf uygulamada da yazar, kaldırılmaz
    "tr": f'Vikisözlük’ten derlendiler ve <a href="{_L}">CC BY-SA 4.0</a> lisansı taşırlar; aynı lisansla kullanabilirsin.',
    "en": f'they were compiled from Wiktionary and carry the <a href="{_L}">CC BY-SA 4.0</a> licence; you may reuse them under the same licence.',
    "de": f'Sie wurden aus dem Wiktionary zusammengestellt und stehen unter der Lizenz <a href="{_L}">CC BY-SA 4.0</a>; du darfst sie unter derselben Lizenz weiterverwenden.',
}

METIN = {
    "tr": {
        "ad": "Türkçe", "tarih": "Son güncelleme: 28 Aralık 2026",
        "baslik": "Düğme dik, kelimeleri bağla",
        "slogan": "Her kelimenin başı ve sonu eksik. Boşluklara iki harfli düğmeler dik: bir düğme bir kelimeyi bitirir, sonrakini başlatır. Bütün kelimeler bağlanınca halka kapanır.",
        "ozellik": [("Acele yok", "Bölümlerde süre sınırı ve can yok. Takılırsan ipucu alırsın."),
                    ("On dilde kelime", "Kelimelerin dilini uygulamanın dilinden ayrı seçebilirsin."),
                    ("Günün halkası", "Her gün herkese aynı halka çıkar. Sonucunu istersen resim olarak paylaşırsın; kelimeler görünmez."),
                    ("İnternetsiz de oynanır", "Bütün kelimeler uygulamanın içinde gelir.")],
        "yakinda": "iPhone ve Android sürümü hazırlanıyor.",
        "gizlilik": "Gizlilik", "kosullar": "Kullanım koşulları", "kisaca": "Kısaca",
        "ozet": ["Hesap açmazsın. Satın almadıysan reklam görürsün; ilgine göre reklam yalnız sen seçersen gösterilir.",
                 "Bölümlerin ve sonuçların telefonunda kalır; biz göremeyiz.",
                 "Sonuç resmini yalnız sen paylaşırsın."],
        "p": [("Biz kimiz", ["Buttonword'u IDL Dynamics geliştirir. İletişim: " + M]),
              ("Telefonunda tutulanlar", ["Şunlar yalnız telefonunda saklanır:", ["açtığın bölümler ve yıldızların", "günün halkasındaki sonuçların", "ayarların"], "Bunlar bize gelmez, biz göremeyiz."]),
              ("Bilgi ne zaman telefondan çıkar", ["Sonucunu paylaştığında resim, seçtiğin kişiye ya da uygulamaya gider. Resimde süren ve aldığın ipucu sayısı yazar, kelimeler görünmez.",
                "Bize e-posta yazarsan adresin, mesajın, uygulama sürümün ve telefonunun türü bize ulaşır. Bunları yalnız yanıt vermek için kullanırız, en çok 12 ay saklarız. E-postalarımız Google'ın Gmail hizmetinde durur."]),
              R.alim("tr"),
              R.reklam("tr", "Bölümlerin ve sonuçların", True),
              ("Topladığımız veri", ["Uygulama bize veri göndermez. Telefon ayarlarında izin verdiysen Apple ve Google bize kimliğini göstermeyen çökme ve kullanım istatistikleri verebilir."]),
              ("Saklama ve silme", ["Uygulamayı kaldırırsan ilerlemen telefonundan silinir. Telefonunun iCloud ya da Google yedeği açıksa ilerlemen o yedekte bulunabilir; yedeği telefon ayarlarından sen yönetirsin. Bizde kopyası yok."]),
              ("Hakların", ["Bize yazdığın e-postaları görmeyi, düzeltmeyi ya da silmeyi " + M + " adresinden isteyebilirsin; 6698 sayılı Kanun'un (KVKK) 11. maddesindeki hakların geçerlidir, en geç 30 gün içinde ücretsiz yanıtlarız."]),
              ("Çocuklar", ["Buttonword 16 yaş ve üstü için hazırlandı; çocuklara yönelik değildir."]),
              ("Değişiklikler", ["Uygulamanın veriyle ilişkisi değişirse bu sayfayı ve yukarıdaki tarihi güncelleriz."])],
        "t": [("Uygulama", ["Buttonword bir kelime oyunudur. IDL Dynamics sunar. Kullanarak bu koşulları kabul edersin."]),
              ("İlerlemen", ["İlerlemen telefonunda durur; bizde kopyası yok. Telefon kaybolur ya da uygulama kaldırılırsa biz geri getiremeyiz."]),
              ("Kullanım", ["Oyunu istediğin kadar oynayabilir, görüntülerini ve videolarını paylaşabilirsin. Oyunu kopyalayıp satamazsın. Kelime listeleri bunun dışındadır: " + WIKI["tr"]]),
              ("Fiyat", ["Bütün bölümler ve günün halkası ücretsizdir; reklam gösterilir. İstersen bir kez ödeyip reklamları kaldırırsın; abonelik değildir. Fiyatı satın almadan önce uygulamada görürsün.", R.IADE["tr"]]),
              ("Sorumluluk", ["Uygulamanın çalışması için uğraşırız ama kesintisiz ya da hatasız olacağını garanti edemeyiz. Kanunun izin verdiği ölçüde dolaylı zararlardan sorumlu değiliz. Tüketici olarak yasal hakların saklıdır."]),
              ("App Store", ["Uygulamayı App Store'dan indirdiysen " + E("Apple'ın standart lisans sözleşmesi") + " de geçerlidir."]),
              ("Hukuk ve iletişim", ["Türkiye Cumhuriyeti hukuku uygulanır; yaşadığın ülkenin vazgeçilemez tüketici hakları saklıdır. Soruların için: " + M])],
    },
    "en": {
        "ad": "English", "tarih": "Last updated: 28 December 2026",
        "baslik": "Sew buttons, link the words",
        "slogan": "Every word is missing its start and end. Sew two-letter buttons into the gaps: each one ends a word and starts the next. When all the words are linked, the chain closes.",
        "ozellik": [("No rush", "The levels have no time limit and no lives. If you get stuck, take a hint."),
                    ("Words in ten languages", "You can choose the word language apart from the app language."),
                    ("Daily chain", "Everyone gets the same chain each day. You can share your result as a picture; it doesn’t show the words."),
                    ("Plays offline too", "All the words come inside the app.")],
        "yakinda": "The iPhone and Android versions are on the way.",
        "gizlilik": "Privacy", "kosullar": "Terms of use", "kisaca": "In short",
        "ozet": ["No account. If you haven’t bought it, you see ads; ads based on your interests appear only if you choose them.",
                 "Your levels and results stay on your phone; we can’t see them.",
                 "Only you share your result picture."],
        "p": [("Who we are", ["Buttonword is made by IDL Dynamics. Contact: " + M]),
              ("What stays on your phone", ["These are stored only on your phone:", ["the levels you have opened and your stars", "your results on the daily chain", "your settings"], "None of this is sent to us, and we can’t see it."]),
              ("When information leaves your phone", ["When you share a result, the picture goes to the person or app you pick. It shows your time and how many hints you took, not the words.",
                "If you email us, we receive your address, your message, your app version and your type of phone. We use these only to reply and keep them for at most 12 months. Our email is held in Google’s Gmail service."]),
              R.alim("en"),
              R.reklam("en", "Your levels and results", True),
              ("What we collect", ["The app sends us no data. If you allowed it in your phone settings, Apple and Google may give us crash and usage statistics that don’t identify you."]),
              ("Keeping and deleting", ["Removing the app deletes your progress from the phone. If your phone’s iCloud or Google backup is on, that backup may include your progress; you manage it in your phone settings. We have no copy."]),
              ("Your rights", ["You can ask to see, correct, or delete the emails you’ve sent us at " + M + ". We reply free of charge within the time your local law sets. If you live in the EU or the UK, we handle your email because we have a legitimate interest in answering you; you can object, and you can complain to your data protection authority."]),
              ("Children", ["Buttonword is made for people aged 16 and over. It is not directed at children."]),
              ("Changes", ["If the way the app handles data changes, we’ll update this page and the date above."])],
        "t": [("The app", ["Buttonword is a word game. It is provided by IDL Dynamics. By using it you accept these terms."]),
              ("Your progress", ["Your progress is kept on your phone; we have no copy. If the phone is lost or the app is removed, we can’t bring it back."]),
              ("Using Buttonword", ["You may play as much as you like and share pictures and videos of the game. You may not copy and sell it. The word lists are the exception: " + WIKI["en"]]),
              ("Price", ["All levels and the daily chain are free, with ads. If you like, you pay once to remove the ads; it is not a subscription. The price is shown in the app before you buy.", R.IADE["en"]]),
              ("Liability", ["We work to keep the app running but can’t guarantee it will be uninterrupted or free of errors. To the extent the law allows, we are not liable for indirect losses. Your legal rights as a consumer are not affected."]),
              ("App Store", ["If you downloaded the app from the App Store, " + E("Apple’s standard licence agreement") + " also applies."]),
              ("Law and contact", ["The laws of the Republic of Türkiye apply, without affecting the mandatory consumer rights of the country where you live. Questions: " + M])],
    },
    "de": {
        "ad": "Deutsch", "tarih": "Zuletzt aktualisiert: 28. Dezember 2026",
        "baslik": "Knöpfe nähen, Wörter verbinden",
        "slogan": "Jedem Wort fehlen Anfang und Ende. Nähe Knöpfe mit zwei Buchstaben in die Lücken: Jeder beendet ein Wort und beginnt das nächste. Sind alle Wörter verbunden, schließt sich die Kette.",
        "ozellik": [("Keine Eile", "Die Level haben kein Zeitlimit und keine Leben. Kommst du nicht weiter, nimmst du einen Tipp."),
                    ("Wörter in zehn Sprachen", "Die Sprache der Wörter wählst du unabhängig von der App-Sprache."),
                    ("Kette des Tages", "Jeden Tag bekommen alle dieselbe Kette. Dein Ergebnis kannst du als Bild teilen; die Wörter sind darauf nicht zu sehen."),
                    ("Geht auch offline", "Alle Wörter sind in der App enthalten.")],
        "yakinda": "Die Versionen für iPhone und Android sind in Arbeit.",
        "gizlilik": "Datenschutz", "kosullar": "Bedingungen", "kisaca": "Kurz gesagt",
        "ozet": ["Kein Konto. Ohne Kauf siehst du Werbung; Werbung nach deinen Interessen nur, wenn du sie wählst.",
                 "Deine Level und Ergebnisse bleiben auf deinem Telefon; wir können sie nicht sehen.",
                 "Dein Ergebnisbild teilst nur du selbst."],
        "p": [("Wer wir sind", ["Buttonword wird von IDL Dynamics entwickelt. Kontakt: " + M]),
              ("Was auf deinem Telefon bleibt", ["Nur auf deinem Telefon gespeichert sind:", ["deine geöffneten Level und Sterne", "deine Ergebnisse bei der Kette des Tages", "deine Einstellungen"], "Nichts davon geht an uns, und wir können es nicht sehen."]),
              ("Wann Daten dein Telefon verlassen", ["Wenn du ein Ergebnis teilst, geht das Bild an die Person oder App, die du auswählst. Es zeigt deine Zeit und die Zahl deiner Tipps, nicht die Wörter.",
                "Wenn du uns eine E-Mail schreibst, erhalten wir deine Adresse, deine Nachricht, deine App-Version und deinen Telefontyp. Wir nutzen das nur, um zu antworten, und bewahren es höchstens 12 Monate auf. Unsere E-Mails liegen beim Google-Dienst Gmail."]),
              ("Käufe", ["Die Zahlung läuft über Apple oder Google. Deine Kartendaten sehen wir nicht. Die App erfährt vom Store nur, ob dein Kauf gültig ist. Apple und Google geben uns Verkaufsberichte, in denen dein Name nicht steht."]),
              R.reklam("de", "Deine Level und Ergebnisse", True),
              ("Welche Daten wir erheben", ["Die App sendet uns keine Daten. Wenn du es in den Telefoneinstellungen erlaubt hast, können Apple und Google uns Absturz- und Nutzungsstatistiken geben, die dich nicht erkennbar machen."]),
              ("Speichern und Löschen", ["Wenn du die App entfernst, wird dein Spielstand vom Telefon gelöscht. Ist das iCloud- oder Google-Backup deines Telefons an, kann es deinen Spielstand enthalten; du verwaltest es in den Telefoneinstellungen. Wir haben keine Kopie."]),
              ("Deine Rechte", ["Unter " + M + " kannst du Auskunft über deine E-Mails an uns verlangen und sie berichtigen oder löschen lassen. Wir antworten kostenlos innerhalb der gesetzlichen Frist. Rechtsgrundlage ist unser berechtigtes Interesse, dir zu antworten (Art. 6 Abs. 1 Buchst. f DSGVO); du kannst widersprechen und dich bei deiner Datenschutzbehörde beschweren."]),
              ("Kinder", ["Buttonword ist für Personen ab 16 Jahren gedacht und richtet sich nicht an Kinder."]),
              ("Änderungen", ["Wenn sich der Umgang der App mit Daten ändert, aktualisieren wir diese Seite und das Datum oben."])],
        "t": [("Die App", ["Buttonword ist ein Wortspiel. Anbieter ist IDL Dynamics. Mit der Nutzung stimmst du diesen Bedingungen zu."]),
              ("Dein Spielstand", ["Dein Spielstand liegt auf deinem Telefon; wir haben keine Kopie. Geht das Telefon verloren oder wird die App entfernt, können wir ihn nicht wiederherstellen."]),
              ("Nutzung", ["Du darfst so viel spielen, wie du willst, und Bilder und Videos vom Spiel teilen. Du darfst das Spiel nicht kopieren und verkaufen. Ausgenommen sind die Wortlisten: " + WIKI["de"]]),
              ("Preis", ["Alle Level und die Kette des Tages sind kostenlos und mit Werbung. Wenn du magst, zahlst du einmal und die Werbung verschwindet; es ist kein Abo. Den Preis siehst du in der App, bevor du kaufst.",
                "Zahlung und Erstattung laufen über Apple oder Google; dafür gelten deren Bedingungen. Auf einem neuen Telefon mit demselben Store-Konto tippst du auf „Kauf zurückholen“."]),
              ("Haftung", ["Wir tun viel dafür, dass die App läuft, können aber nicht garantieren, dass sie ohne Unterbrechung oder Fehler funktioniert. Soweit das Gesetz es zulässt, haften wir nicht für mittelbare Schäden. Deine gesetzlichen Rechte als Verbraucher bleiben unberührt."]),
              ("App Store", ["Wenn du die App aus dem App Store geladen hast, gilt zusätzlich " + E("Apples Standard-Lizenzvertrag") + "."]),
              ("Recht und Kontakt", ["Es gilt das Recht der Republik Türkei; zwingende Verbraucherrechte des Landes, in dem du lebst, bleiben unberührt. Fragen: " + M])],
    },
}


if __name__ == "__main__":
    sys.exit(S.main(sys.modules[__name__]))
