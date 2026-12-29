#!/usr/bin/env python3
"""Reklam ve satın alma bölümleri (K-527): üç uygulamanın sayfalarında ortak cümleler.

Unity LevelPlay'in resmî veri beyanı ve uygulamaların ölçülen davranışı: ilgiye göre reklam yalnız seçene (Ebato, Gradika),
Qadaly'de hiç yok; satın alanda reklam kodu başlamaz."""
UNITY = "https://unity.com/legal/privacy-policy"


def U(ad):
    return f'<a href="{UNITY}">{ad}</a>'


# dil → (başlık, ne toplanır, ayar dosyası, kaldırma). {koru}: reklam ağına verilmeyen kayıt.
ORTAK = {
    "tr": ("Reklamlar",
           "Satın almadıysan uygulama reklam gösterir. Reklamları Unity LevelPlay ve reklam ortakları sunar. Bunun için telefonunun türünü, internet adresini (IP), bundan çıkan yaklaşık konumunu, bir cihaz kimliğini ve reklamla etkileşimini işleyebilirler. {koru} onlara verilmez. Ayrıntı: "
           + U("Unity gizlilik politikası") + ".",
           "Uygulama açılırken sitemizden reklam ayarlarını ve son sürüm numarasını içeren küçük dosyalar indirir; seninle ilgili bilgi göndermez.",
           "Satın aldığında reklamların hepsi kalkar."),
    "en": ("Ads",
           "If you haven’t bought the app, it shows ads. They are served by Unity LevelPlay and its ad partners. To do this, they may process your type of phone, your internet (IP) address, the approximate location it suggests, a device identifier, and how you interact with ads. {koru} are not given to them. Details: "
           + U("Unity privacy policy") + ".",
           "When it starts, the app downloads small files with ad settings and the latest version number from our website; it sends no information about you.",
           "Buying the upgrade removes all ads."),
    "de": ("Werbung",
           "Wenn du nicht gekauft hast, zeigt die App Werbung. Sie kommt von Unity LevelPlay und dessen Werbepartnern. Dafür können sie deinen Telefontyp, deine Internetadresse (IP), den daraus abgeleiteten ungefähren Standort, eine Gerätekennung und deine Reaktion auf Werbung verarbeiten. {koru} erhalten sie nicht. Mehr dazu: "
           + U("Datenschutzerklärung von Unity") + ".",
           "Beim Start lädt die App kleine Dateien mit Werbeeinstellungen und der neuesten Versionsnummer von unserer Website; Angaben über dich sendet sie dabei nicht.",
           "Mit dem Kauf verschwindet die Werbung ganz."),
    "id": ("Iklan",
           "Jika {sen} belum membeli, aplikasi menampilkan iklan. Iklan disediakan oleh Unity LevelPlay dan mitra iklannya. Untuk itu mereka dapat memproses jenis ponsel, alamat internet (IP), perkiraan lokasi dari alamat itu, pengenal perangkat, dan interaksi {sen} dengan iklan. {koru} tidak diberikan kepada mereka. Selengkapnya: "
           + U("kebijakan privasi Unity") + ".",
           "Saat dibuka, aplikasi mengunduh berkas kecil berisi pengaturan iklan dan nomor versi terbaru dari situs kami; tidak ada informasi tentang {sen} yang dikirim.",
           "Setelah {sen} membeli, semua iklan hilang."),
    "pt": ("Anúncios",
           "Se você não comprou, o app mostra anúncios. Eles são fornecidos pela Unity LevelPlay e seus parceiros de publicidade. Para isso, eles podem tratar o tipo do seu celular, seu endereço de internet (IP), a localização aproximada que ele indica, um identificador do aparelho e a sua interação com os anúncios. {koru} não são entregues a eles. Mais detalhes: "
           + U("política de privacidade da Unity") + ".",
           "Ao abrir, o app baixa do nosso site pequenos arquivos com as configurações dos anúncios e o número da versão mais recente; nenhuma informação sobre você é enviada.",
           "Com a compra, todos os anúncios somem."),
    "vi": ("Quảng cáo",
           "Nếu bạn chưa mua, ứng dụng hiển thị quảng cáo. Quảng cáo do Unity LevelPlay và các đối tác quảng cáo cung cấp. Để làm việc đó, họ có thể xử lý loại điện thoại, địa chỉ internet (IP), vị trí gần đúng suy ra từ địa chỉ đó, một mã nhận dạng thiết bị và cách bạn tương tác với quảng cáo. {koru} không được chuyển cho họ. Chi tiết: "
           + U("chính sách quyền riêng tư của Unity") + ".",
           "Khi mở, ứng dụng tải từ trang web của chúng tôi các tệp nhỏ chứa cài đặt quảng cáo và số phiên bản mới nhất; không gửi thông tin nào về bạn.",
           "Khi bạn mua, mọi quảng cáo đều biến mất."),
}
# İlgiye göre reklam: kullanıcı seçer. Düğme adı uygulamadaki `reklamIlgi`.
SECIM = {
    "tr": "İlgine göre reklam yalnız sen “İlgime göre reklam” seçersen gösterilir; o zaman telefonunun reklam kimliği de kullanılır. Kararını Ayarlar'dan değiştirebilirsin.",
    "en": "Ads based on your interests appear only if you choose “Ads based on my interests”; your phone’s advertising ID is then used too. You can change this in Settings.",
    "de": "Werbung nach deinen Interessen siehst du nur, wenn du „Werbung nach Interessen“ wählst; dann wird auch die Werbe-ID deines Telefons verwendet. In den Einstellungen kannst du das ändern.",
    "id": "Iklan sesuai minat hanya muncul jika {sen} memilih “Iklan sesuai minat saya”; ID iklan ponsel juga dipakai. Pilihan ini bisa diubah di Pengaturan.",
    "pt": "Anúncios conforme os seus interesses só aparecem se você escolher “Anúncios do meu interesse”; nesse caso, o ID de publicidade do celular também é usado. Você pode mudar isso em Ajustes.",
    "vi": "Quảng cáo theo sở thích chỉ xuất hiện khi bạn chọn “Quảng cáo theo sở thích”; khi đó mã quảng cáo của điện thoại cũng được dùng. Bạn có thể đổi lựa chọn trong Cài đặt.",
}
GENEL = {
    "tr": "Kişiselleştirilmiş reklam istemeyiz ve telefonunun reklam kimliğini kullanmayız; çünkü bu uygulamayı kullanman bile inancınla ilgili bir bilgidir.",
    "en": "We ask for non-personalized ads only and do not use your phone’s advertising ID, because even using this app says something about your faith.",
    "id": "Kami hanya meminta iklan yang tidak dipersonalisasi dan tidak memakai ID iklan ponselmu, karena memakai aplikasi ini saja sudah menunjukkan sesuatu tentang keyakinanmu.",
}
ALIM = {
    "tr": ("Satın alma", "Ödemeyi Apple ya da Google alır. Kart bilgini görmeyiz. Uygulama yalnız satın almanın geçerli olup olmadığını mağazadan öğrenir. Apple ve Google bize satış raporu verir; raporda adın yer almaz."),
    "en": ("Purchases", "Apple or Google takes the payment. We don’t see your card details. The app only learns from the store whether your purchase is valid. Apple and Google give us sales reports that don’t include your name."),
    "id": ("Pembelian", "Pembayaran diterima oleh Apple atau Google. Kami tidak melihat data kartu {sen}. Aplikasi hanya mengetahui dari toko apakah pembelian itu sah. Apple dan Google memberi kami laporan penjualan yang tidak memuat nama {sen}."),
    "pt": ("Compras", "O pagamento é feito à Apple ou ao Google. Não vemos os dados do seu cartão. O app só fica sabendo pela loja se a compra é válida. A Apple e o Google nos enviam relatórios de vendas que não trazem o seu nome."),
    "vi": ("Mua hàng", "Apple hoặc Google nhận thanh toán. Chúng tôi không thấy thông tin thẻ của bạn. Ứng dụng chỉ biết từ cửa hàng rằng giao dịch có hợp lệ hay không. Apple và Google gửi cho chúng tôi báo cáo doanh số không có tên bạn."),
}
IADE = {
    "tr": "Ödemeyi ve iadeyi Apple ya da Google yürütür; onların koşulları geçerlidir. Aynı mağaza hesabıyla yeni telefonda “Satın almayı geri yükle” diyebilirsin.",
    "en": "Apple or Google handles payment and refunds under its own terms. On a new phone with the same store account, choose “Restore purchase”.",
    "id": "Pembayaran dan pengembalian dana ditangani Apple atau Google menurut ketentuan mereka. Di ponsel baru dengan akun toko yang sama, pilih “Pulihkan pembelian”.",
    "pt": "O pagamento e o reembolso ficam a cargo da Apple ou do Google, segundo as condições deles. Em um celular novo com a mesma conta da loja, escolha “Restaurar compra”.",
    "vi": "Apple hoặc Google xử lý thanh toán và hoàn tiền theo điều khoản của họ. Trên điện thoại mới dùng cùng tài khoản cửa hàng, hãy chọn “Khôi phục giao dịch mua”.",
}


def reklam(dil, koru, secim, sen=""):
    """Gizlilik sayfasının reklam bölümü."""
    ad, ne, ayar, kalkar = ORTAK[dil]
    return ad, [x.replace("{koru}", koru).replace("{sen}", sen) for x in (ne, (SECIM if secim else GENEL)[dil], ayar + " " + kalkar)]


def alim(dil, sen=""):
    ad, metin = ALIM[dil]
    return ad, [metin.replace("{sen}", sen)]
