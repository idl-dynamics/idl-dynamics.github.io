#!/usr/bin/env python3
"""Gradika sayfaları: gradika/<dil>/{index,privacy,terms}.html + gradika/index.html.

Uygulama Ayarlar ekranından bu adresleri açar (kagit_okuma/uygulama/lib/ekran/ayarlar.dart). Metin uygulamanın ölçülen
davranışını anlatır (docs/guvenlik/VERI_VE_IZINLER.md); davranış değişince önce burası değişir.
  python3 go/gradika.py [--denetle]"""
import html
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
SITE = "https://idldynamics.com/gradika"
POSTA = "idldynamics@gmail.com"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
TARIH = "2026-12-24"
M = f'<a href="mailto:{POSTA}">{POSTA}</a>'


def E(ad):
    return f'<a href="{EULA}">{ad}</a>'


METIN = {
    "tr": {
        "ad": "Türkçe", "tarih": "Son güncelleme: 24 Aralık 2026",
        "baslik": "Sınav kâğıtlarını telefonunla oku",
        "slogan": "Formu yazdır, öğrenciler işaretlesin, kâğıdı kameraya göster. Puanlar ve soru analizi hazır.",
        "ozellik": [("Emin olmadığını sorar", "Silik ya da çift işareti sessizce geçmez; görüntüsünü gösterir, kararı sen verirsin."),
                    ("İnternetsiz çalışır", "Hesap açmazsın. Öğrenci bilgileri telefonunda kalır."),
                    ("Test ve açık uçlu", "Test soruları ile öğretmenin puanladığı açık uçlu sorular aynı formda olabilir."),
                    ("Soru analizi", "Hangi sorunun zor geldiğini görür, sonuçları PDF ya da Excel olarak paylaşırsın.")],
        "yakinda": "iPhone ve Android sürümü hazırlanıyor.",
        "gizlilik": "Gizlilik politikası", "kosullar": "Kullanım koşulları", "kisaca": "Kısaca",
        "ozet": ["Hesap, reklam ve kullanım takibi yok.",
                 "Öğrenci adları, numaralar ve puanlar telefonunda kalır; biz göremeyiz.",
                 "Bilgi telefondan yalnız sen paylaşınca ya da yazdırınca çıkar."],
        "p": [("Biz kimiz", ["Gradika'yı IDL Dynamics geliştirir. İletişim: " + M]),
              ("Telefonunda tutulanlar", ["Şunlar yalnız telefonunda saklanır:", ["sınavların, cevap anahtarların ve ayarların", "eklersen sınıf listen (öğrenci adı ve numarası)", "okunan kâğıtlardaki işaretler ve puanlar", "uygulamanın emin olamadığı işaretlerin küçük görüntüsü"], "Kâğıdın tam görüntüsü saklanmaz. Sınıf listesi eklemek zorunlu değildir; uygulama yalnız numarayla da çalışır."]),
              ("Kamera ve fotoğraflar", ["Kamera yalnız kâğıdı okumak için kullanılır. Görüntü telefonda işlenir, kaydedilmez ve gönderilmez. Fotoğraftan okutursan uygulama yalnız seçtiğin fotoğrafları görür."]),
              ("Bilgi ne zaman telefondan çıkar", ["Form, rapor, Excel ya da yedek dosyasını paylaştığında ya da yazdırdığında dosya seçtiğin uygulamaya gider. Yedek dosyası şifreli değildir; öğrenci adlarını ve sonuçları içerir, güvenli bir yerde tut.",
                "Bize e-posta yazarsan adresin, mesajın, uygulama sürümün ve telefonunun türü bize ulaşır. Bunları yalnız yanıt vermek için kullanırız, en çok 12 ay saklarız. E-postalarımız Google'ın Gmail hizmetinde durur."]),
              ("Topladığımız veri", ["Uygulama bize veri göndermez. Telefon ayarlarında izin verdiysen Apple ve Google bize kimliğini göstermeyen çökme ve indirme istatistikleri verebilir."]),
              ("Öğrenci bilgileri", ["Hangi öğrencinin bilgisini girdiğine sen ya da okulun karar verir. Öğrencileri ve velileri bilgilendirmek gerekiyorsa bu da size düşer. Biz bu bilgilere erişemeyiz."]),
              ("Saklama ve silme", ["Bilgiler sen silene kadar telefonda kalır. Sınavı, kâğıdı ve sınıfı uygulamanın içinden silebilirsin. Uygulamayı kaldırırsan hepsi silinir.",
                "Bilgiler iCloud ya da Google yedeğine girmez. Telefon değiştirmeden önce Ayarlar'dan yedek al."]),
              ("Hakların", ["6698 sayılı Kanun'un (KVKK) 11. maddesindeki haklarını, bize yazdığın e-postalar için " + M + " adresinden kullanabilirsin; en geç 30 gün içinde ücretsiz yanıtlarız. Öğrenci bilgileri bizde olmadığı için bu istekler öğretmene ya da okula yapılır."]),
              ("Çocuklar", ["Gradika öğretmenler içindir, çocuklara yönelik değildir."]),
              ("Değişiklikler", ["Uygulamanın veriyle ilgili davranışı değişirse bu sayfayı ve üstteki tarihi güncelleriz."])],
        "t": [("Uygulama", ["Gradika, sınav formu hazırlayıp doldurulmuş kâğıtları telefonla okumana yardım eder. Uygulamayı IDL Dynamics sunar. Kullanarak bu koşulları kabul etmiş olursun."]),
              ("Sonuçları denetle", ["Işık, baskı ve işaretleme biçimi okumayı etkiler; hatalı okuma olabilir. Uygulamanın sorduğu işaretleri yanıtla ve notu kaydetmeden önce birkaç kâğıdı elle karşılaştır. Not kararı sana aittir."]),
              ("Bilgilerin ve yedeğin", ["Girdiğin bilgiler telefonunda durur; bizde kopyası yoktur. Telefon kaybolur ya da uygulama kaldırılırsa onları geri getiremeyiz. Düzenli yedek al."]),
              ("Kullanım", ["Uygulamayı kendi derslerin ve okulun için kullanabilir, hazırladığın formları dilediğin kadar yazdırabilirsin. Uygulamayı kopyalayıp satamaz, başkasının bilgisini izinsiz işlemek için kullanamazsın."]),
              ("Ücret", ["Şu anki sürümde ödeme alınmaz. İleride ücretli bir seçenek sunarsak fiyatı ve koşulları satın almadan önce uygulamada gösterilir; onayın olmadan ücret alınmaz."]),
              ("Resmî kurumlarla ilgisi yoktur", ["Gradika bağımsız bir uygulamadır; hiçbir bakanlığı, okulu ya da sınav kurumunu temsil etmez."]),
              ("Sorumluluk", ["Uygulamayı çalışır tutmak için çaba gösteririz ama kesintisiz ya da hatasız olacağını garanti edemeyiz. Yasanın izin verdiği ölçüde dolaylı zararlardan sorumlu değiliz. Tüketici olarak yasadan doğan hakların saklıdır."]),
              ("App Store", ["Uygulamayı App Store'dan indirdiysen " + E("Apple'ın standart lisans sözleşmesi") + " de geçerlidir."]),
              ("Hukuk ve iletişim", ["Türkiye Cumhuriyeti hukuku uygulanır; yaşadığın ülkenin zorunlu tüketici hakları saklıdır. Soruların için: " + M])],
    },
    "en": {
        "ad": "English", "tarih": "Last updated: 24 December 2026",
        "baslik": "Grade test papers with your phone",
        "slogan": "Print the form, let students mark it, show the paper to your camera. Scores and question analysis are ready.",
        "ozellik": [("Asks when it isn’t sure", "It never skips a faint or double mark in silence. It shows you the mark, and you decide."),
                    ("Works offline", "There’s no account to create. Student details stay on your phone."),
                    ("Multiple choice and written", "Multiple-choice questions and written answers you score yourself can share one form."),
                    ("Question analysis", "See which questions were hard, then share results as PDF or Excel.")],
        "yakinda": "The iPhone and Android versions are on the way.",
        "gizlilik": "Privacy policy", "kosullar": "Terms of use", "kisaca": "In short",
        "ozet": ["No account, no ads, no usage tracking.",
                 "Student names, numbers, and scores stay on your phone. We can’t see them.",
                 "Information leaves your phone only when you share or print it."],
        "p": [("Who we are", ["Gradika is made by IDL Dynamics. Contact: " + M]),
              ("What stays on your phone", ["These are stored only on your phone:", ["your exams, answer keys, and settings", "your class list, if you add one (student names and numbers)", "the marks and scores from the papers you scan", "a small picture of any mark the app wasn’t sure about"], "The full picture of the paper isn’t kept. A class list is optional; the app also works with numbers only."]),
              ("Camera and photos", ["The camera is used only to read papers. The picture is processed on your phone and is never saved or sent. If you read from photos, the app sees only the photos you choose."]),
              ("When information leaves your phone", ["When you share or print a form, report, Excel file, or backup, the file goes to the app you pick. The backup file isn’t encrypted. It contains student names and results, so keep it somewhere safe.",
                "If you email us, we receive your address, your message, your app version, and your phone type. We use them only to reply and keep them for up to 12 months. Our email is hosted by Google’s Gmail."]),
              ("What we collect", ["The app doesn’t send us any data. If you allow it in your phone’s settings, Apple and Google may give us crash and download statistics that don’t identify you."]),
              ("Student information", ["You or your school decide which students’ details to enter. If students or parents need to be informed, that is also up to you. We have no access to this information."]),
              ("Keeping and deleting", ["Information stays on your phone until you delete it. You can delete exams, papers, and classes in the app. Uninstalling the app deletes everything.",
                "This information isn’t included in iCloud or Google backups. Before you change phones, back up from Settings."]),
              ("Your rights", ["You can ask to see, correct, or delete the emails you’ve sent us at " + M + ". We reply within the time your local law sets. Because we don’t hold student information, those requests go to the teacher or school."]),
              ("Children", ["Gradika is for teachers. It isn’t directed at children."]),
              ("Changes", ["If the way the app handles data changes, we’ll update this page and the date above."])],
        "t": [("The app", ["Gradika helps you create exam forms and read completed papers with your phone. It is provided by IDL Dynamics. By using it, you accept these terms."]),
              ("Check the results", ["Light, print quality, and the way students mark affect reading, so mistakes can happen. Answer the marks the app asks about, and compare a few papers by hand before you record grades. The grading decision is yours."]),
              ("Your information and backups", ["What you enter stays on your phone; we don’t have a copy. If your phone is lost or the app is removed, we can’t restore it. Back up regularly."]),
              ("Using Gradika", ["You may use the app for your own classes and school, and print as many of your forms as you like. You may not copy and sell the app, or use it to process someone’s information without permission."]),
              ("Price", ["The current version takes no payments. If we offer a paid option later, the price and terms will be shown in the app before you buy. You won’t be charged without your approval."]),
              ("No official affiliation", ["Gradika is an independent app. It doesn’t represent any ministry, school, or examination body."]),
              ("Liability", ["We work to keep the app running but can’t promise that it will be uninterrupted or error-free. As far as the law allows, we aren’t liable for indirect losses. Your legal rights as a consumer are not affected."]),
              ("App Store", ["If you downloaded the app from the App Store, " + E("Apple’s standard licence agreement") + " also applies."]),
              ("Law and contact", ["The laws of the Republic of Türkiye apply, without affecting the mandatory consumer rights of the country where you live. Questions: " + M])],
    },
    "id": {
        "ad": "Bahasa Indonesia", "tarih": "Terakhir diperbarui: 24 Desember 2026",
        "baslik": "Koreksi lembar ujian dengan ponsel",
        "slogan": "Cetak lembar jawaban, siswa mengisinya, lalu arahkan kamera ke lembar itu. Nilai dan analisis soal langsung siap.",
        "ozellik": [("Bertanya saat tidak yakin", "Tanda yang samar atau ganda tidak dilewati begitu saja. Gambarnya ditampilkan, Anda yang memutuskan."),
                    ("Bekerja tanpa internet", "Tidak perlu membuat akun. Data siswa tetap di ponsel Anda."),
                    ("Pilihan ganda dan esai", "Soal pilihan ganda dan esai yang Anda nilai sendiri bisa ada dalam satu lembar."),
                    ("Analisis soal", "Lihat soal mana yang sulit, lalu bagikan hasilnya sebagai PDF atau Excel.")],
        "yakinda": "Versi iPhone dan Android sedang disiapkan.",
        "gizlilik": "Kebijakan privasi", "kosullar": "Ketentuan penggunaan", "kisaca": "Ringkasnya",
        "ozet": ["Tanpa akun, tanpa iklan, tanpa pelacakan penggunaan.",
                 "Nama, nomor, dan nilai siswa tetap di ponsel Anda. Kami tidak dapat melihatnya.",
                 "Informasi keluar dari ponsel hanya saat Anda membagikan atau mencetaknya."],
        "p": [("Siapa kami", ["Gradika dibuat oleh IDL Dynamics. Kontak: " + M]),
              ("Yang tersimpan di ponsel Anda", ["Hal berikut hanya disimpan di ponsel Anda:", ["ujian, kunci jawaban, dan pengaturan Anda", "daftar kelas jika Anda menambahkannya (nama dan nomor siswa)", "tanda dan nilai dari lembar yang dibaca", "gambar kecil dari tanda yang belum pasti bagi aplikasi"], "Gambar lembar secara utuh tidak disimpan. Daftar kelas tidak wajib; aplikasi juga bekerja hanya dengan nomor."]),
              ("Kamera dan foto", ["Kamera hanya dipakai untuk membaca lembar. Gambar diproses di ponsel, tidak disimpan, dan tidak dikirim. Jika Anda membaca dari foto, aplikasi hanya melihat foto yang Anda pilih."]),
              ("Kapan informasi keluar dari ponsel", ["Saat Anda membagikan atau mencetak lembar, laporan, file Excel, atau cadangan, file itu masuk ke aplikasi yang Anda pilih. File cadangan tidak dienkripsi dan berisi nama serta hasil siswa, jadi simpan di tempat yang aman.",
                "Jika Anda mengirim email kepada kami, kami menerima alamat email, pesan, versi aplikasi, dan jenis ponsel Anda. Kami memakainya hanya untuk membalas dan menyimpannya paling lama 12 bulan. Email kami berada di layanan Gmail milik Google."]),
              ("Data yang kami kumpulkan", ["Aplikasi tidak mengirim data kepada kami. Jika Anda mengizinkannya di pengaturan ponsel, Apple dan Google dapat memberi kami statistik gangguan dan unduhan yang tidak menunjukkan identitas Anda."]),
              ("Informasi siswa", ["Anda atau sekolah yang menentukan data siswa mana yang dimasukkan. Jika siswa atau orang tua perlu diberi tahu, itu juga tanggung jawab Anda atau sekolah. Kami tidak memiliki akses ke informasi ini."]),
              ("Penyimpanan dan penghapusan", ["Informasi tetap di ponsel sampai Anda menghapusnya. Ujian, lembar, dan kelas dapat dihapus di dalam aplikasi. Jika aplikasi dihapus dari ponsel, semuanya ikut terhapus.",
                "Informasi ini tidak masuk ke cadangan iCloud atau Google. Sebelum mengganti ponsel, buat cadangan dari Pengaturan."]),
              ("Hak Anda", ["Anda dapat meminta untuk melihat, memperbaiki, atau menghapus email yang pernah Anda kirim melalui " + M + ". Kami membalas dalam batas waktu yang ditetapkan hukum di negara Anda. Karena kami tidak menyimpan informasi siswa, permintaan tentang hal itu diajukan kepada guru atau sekolah."]),
              ("Anak-anak", ["Gradika dibuat untuk guru dan tidak ditujukan untuk anak-anak."]),
              ("Perubahan", ["Jika cara aplikasi menangani data berubah, kami memperbarui halaman ini dan tanggal di atas."])],
        "t": [("Aplikasi", ["Gradika membantu Anda membuat lembar ujian dan membaca lembar yang sudah diisi dengan ponsel. Aplikasi ini disediakan oleh IDL Dynamics. Dengan menggunakannya, Anda menyetujui ketentuan ini."]),
              ("Periksa hasilnya", ["Cahaya, mutu cetak, dan cara siswa mengisi memengaruhi pembacaan, sehingga kesalahan bisa terjadi. Jawab tanda yang ditanyakan aplikasi dan bandingkan beberapa lembar secara manual sebelum mencatat nilai. Keputusan nilai ada pada Anda."]),
              ("Informasi dan cadangan Anda", ["Yang Anda masukkan tersimpan di ponsel; kami tidak memiliki salinannya. Jika ponsel hilang atau aplikasi dihapus, kami tidak dapat mengembalikannya. Buat cadangan secara rutin."]),
              ("Penggunaan", ["Anda boleh memakai aplikasi untuk kelas dan sekolah Anda serta mencetak lembar Anda sebanyak yang diperlukan. Anda tidak boleh menyalin lalu menjual aplikasi, atau memakainya untuk mengolah data orang lain tanpa izin."]),
              ("Harga", ["Versi saat ini tidak memungut pembayaran. Jika nanti ada pilihan berbayar, harga dan ketentuannya ditampilkan di aplikasi sebelum Anda membeli. Tidak ada biaya tanpa persetujuan Anda."]),
              ("Bukan aplikasi resmi", ["Gradika adalah aplikasi independen dan tidak mewakili kementerian, sekolah, atau lembaga ujian mana pun."]),
              ("Tanggung jawab", ["Kami berupaya menjaga aplikasi tetap berjalan, tetapi tidak dapat menjamin aplikasi selalu tersedia atau bebas kesalahan. Sejauh diizinkan hukum, kami tidak bertanggung jawab atas kerugian tidak langsung. Hak Anda sebagai konsumen menurut hukum tetap berlaku."]),
              ("App Store", ["Jika Anda mengunduh aplikasi dari App Store, " + E("perjanjian lisensi standar Apple") + " juga berlaku."]),
              ("Hukum dan kontak", ["Hukum Republik Türkiye berlaku, tanpa mengurangi hak konsumen yang wajib di negara tempat Anda tinggal. Pertanyaan: " + M])],
    },
    "pt": {
        "ad": "Português", "tarih": "Última atualização: 24 de dezembro de 2026",
        "baslik": "Corrija provas com o celular",
        "slogan": "Imprima a folha, os alunos marcam as respostas e você mostra a folha à câmera. As notas e a análise das questões ficam prontas.",
        "ozellik": [("Pergunta quando não tem certeza", "Uma marcação fraca ou dupla não passa em silêncio. O app mostra a imagem e você decide."),
                    ("Funciona sem internet", "Não é preciso criar conta. Os dados dos alunos ficam no seu celular."),
                    ("Objetivas e discursivas", "Questões objetivas e discursivas, com a nota dada por você, cabem na mesma folha."),
                    ("Análise das questões", "Veja quais questões foram difíceis e compartilhe os resultados em PDF ou Excel.")],
        "yakinda": "As versões para iPhone e Android estão a caminho.",
        "gizlilik": "Política de privacidade", "kosullar": "Termos de uso", "kisaca": "Em resumo",
        "ozet": ["Sem conta, sem anúncios, sem rastreamento de uso.",
                 "Nomes, números e notas dos alunos ficam no seu celular. Nós não temos acesso.",
                 "As informações só saem do celular quando você compartilha ou imprime."],
        "p": [("Quem somos", ["O Gradika é feito pela IDL Dynamics. Contato: " + M]),
              ("O que fica no seu celular", ["Estes dados ficam somente no seu celular:", ["suas provas, gabaritos e ajustes", "a lista da turma, se você adicionar uma (nome e número dos alunos)", "as marcações e notas das folhas lidas", "uma pequena imagem das marcações em que o app teve dúvida"], "A imagem inteira da folha não é guardada. A lista da turma é opcional; o app também funciona só com números."]),
              ("Câmera e fotos", ["A câmera é usada apenas para ler as folhas. A imagem é processada no celular, não é salva nem enviada. Se você ler a partir de fotos, o app vê somente as fotos que você escolher."]),
              ("Quando as informações saem do celular", ["Quando você compartilha ou imprime uma folha, um relatório, um arquivo do Excel ou um backup, o arquivo vai para o app que você escolher. O arquivo de backup não é criptografado e contém nomes e resultados dos alunos; guarde-o em um lugar seguro.",
                "Se você nos escrever por e-mail, recebemos seu endereço, sua mensagem, a versão do app e o tipo de celular. Usamos esses dados apenas para responder e os guardamos por até 12 meses. Nosso e-mail fica no Gmail, do Google."]),
              ("O que coletamos", ["O app não nos envia dados. Se você permitir nos ajustes do celular, a Apple e o Google podem nos fornecer estatísticas de falhas e downloads que não identificam você."]),
              ("Dados dos alunos", ["Você ou sua escola decide quais dados de alunos inserir. Se for preciso informar alunos ou responsáveis, isso também cabe a vocês. Nós não temos acesso a esses dados."]),
              ("Armazenamento e exclusão", ["As informações ficam no celular até você excluí-las. Provas, folhas e turmas podem ser excluídas no app. Ao desinstalar o app, tudo é apagado.",
                "Essas informações não entram no backup do iCloud nem do Google. Antes de trocar de celular, faça um backup em Ajustes."]),
              ("Seus direitos", ["Você pode exercer os direitos previstos na LGPD (Lei nº 13.709/2018) sobre os e-mails que nos enviou escrevendo para " + M + ". Respondemos no prazo definido pela lei do seu país. Como não temos os dados dos alunos, esses pedidos devem ser feitos ao professor ou à escola."]),
              ("Crianças", ["O Gradika é para professores e não é direcionado a crianças."]),
              ("Alterações", ["Se mudar a forma como o app trata os dados, atualizaremos esta página e a data acima."])],
        "t": [("O app", ["O Gradika ajuda você a criar folhas de prova e a ler as folhas preenchidas com o celular. Ele é oferecido pela IDL Dynamics. Ao usá-lo, você aceita estes termos."]),
              ("Confira os resultados", ["A luz, a impressão e a forma de marcar afetam a leitura, e podem ocorrer erros. Responda às marcações sobre as quais o app perguntar e compare algumas folhas à mão antes de lançar as notas. A decisão sobre a nota é sua."]),
              ("Seus dados e o backup", ["O que você insere fica no celular; não temos cópia. Se o celular for perdido ou o app for removido, não podemos recuperar os dados. Faça backups com frequência."]),
              ("Uso", ["Você pode usar o app nas suas aulas e na sua escola e imprimir quantas folhas quiser. Não é permitido copiar e vender o app nem usá-lo para tratar dados de outras pessoas sem autorização."]),
              ("Preço", ["A versão atual não cobra pagamentos. Se oferecermos uma opção paga no futuro, o preço e as condições aparecerão no app antes da compra. Nada será cobrado sem a sua aprovação."]),
              ("Sem vínculo oficial", ["O Gradika é um app independente e não representa nenhum ministério, escola ou banca examinadora."]),
              ("Responsabilidade", ["Trabalhamos para manter o app funcionando, mas não podemos garantir que ele seja ininterrupto ou livre de erros. Na medida permitida pela lei, não respondemos por danos indiretos. Seus direitos legais de consumidor continuam valendo."]),
              ("App Store", ["Se você baixou o app pela App Store, também se aplica o " + E("contrato de licença padrão da Apple") + "."]),
              ("Lei e contato", ["Aplicam-se as leis da República da Turquia, sem prejuízo dos direitos obrigatórios do consumidor do país onde você mora. Dúvidas: " + M])],
    },
    "vi": {
        "ad": "Tiếng Việt", "tarih": "Cập nhật lần cuối: 24 tháng 12 năm 2026",
        "baslik": "Chấm bài thi bằng điện thoại",
        "slogan": "In phiếu, học sinh tô đáp án, rồi đưa phiếu trước camera. Điểm và phân tích câu hỏi có ngay.",
        "ozellik": [("Hỏi lại khi không chắc", "Ô tô mờ hoặc tô hai đáp án không bị bỏ qua. Ứng dụng cho bạn xem hình và bạn quyết định."),
                    ("Hoạt động không cần mạng", "Không cần tạo tài khoản. Thông tin học sinh nằm trên điện thoại của bạn."),
                    ("Trắc nghiệm và tự luận", "Câu trắc nghiệm và câu tự luận do bạn cho điểm có thể nằm trên cùng một phiếu."),
                    ("Phân tích câu hỏi", "Xem câu nào khó, rồi chia sẻ kết quả dưới dạng PDF hoặc Excel.")],
        "yakinda": "Phiên bản iPhone và Android đang được chuẩn bị.",
        "gizlilik": "Chính sách bảo mật", "kosullar": "Điều khoản sử dụng", "kisaca": "Tóm tắt",
        "ozet": ["Không tài khoản, không quảng cáo, không theo dõi việc sử dụng.",
                 "Tên, số và điểm của học sinh nằm trên điện thoại của bạn. Chúng tôi không xem được.",
                 "Thông tin chỉ rời điện thoại khi bạn chia sẻ hoặc in."],
        "p": [("Chúng tôi là ai", ["Gradika do IDL Dynamics phát triển. Liên hệ: " + M]),
              ("Những gì lưu trên điện thoại", ["Những thông tin sau chỉ lưu trên điện thoại của bạn:", ["bài kiểm tra, đáp án và cài đặt của bạn", "danh sách lớp nếu bạn thêm vào (tên và số của học sinh)", "các ô đã tô và điểm của những phiếu đã đọc", "hình nhỏ của những ô mà ứng dụng chưa chắc chắn"], "Hình toàn bộ phiếu không được lưu. Không bắt buộc có danh sách lớp; ứng dụng vẫn hoạt động chỉ với số."]),
              ("Camera và ảnh", ["Camera chỉ dùng để đọc phiếu. Hình ảnh được xử lý trên điện thoại, không lưu và không gửi đi. Nếu bạn đọc từ ảnh, ứng dụng chỉ thấy những ảnh bạn chọn."]),
              ("Khi nào thông tin rời điện thoại", ["Khi bạn chia sẻ hoặc in phiếu, báo cáo, tệp Excel hay bản sao lưu, tệp được chuyển đến ứng dụng bạn chọn. Tệp sao lưu không được mã hóa và có tên cùng kết quả của học sinh, vì vậy hãy cất ở nơi an toàn.",
                "Nếu bạn gửi email cho chúng tôi, chúng tôi nhận được địa chỉ, nội dung thư, phiên bản ứng dụng và loại điện thoại của bạn. Chúng tôi chỉ dùng để trả lời và lưu tối đa 12 tháng. Email của chúng tôi dùng dịch vụ Gmail của Google."]),
              ("Dữ liệu chúng tôi thu thập", ["Ứng dụng không gửi dữ liệu cho chúng tôi. Nếu bạn cho phép trong cài đặt điện thoại, Apple và Google có thể cung cấp cho chúng tôi số liệu về lỗi và lượt tải mà không cho biết bạn là ai."]),
              ("Thông tin học sinh", ["Bạn hoặc nhà trường quyết định nhập thông tin của học sinh nào. Nếu cần thông báo cho học sinh hoặc phụ huynh, việc đó cũng do bạn hoặc nhà trường thực hiện. Chúng tôi không truy cập được thông tin này."]),
              ("Lưu giữ và xóa", ["Thông tin nằm trên điện thoại cho đến khi bạn xóa. Bạn có thể xóa bài kiểm tra, phiếu và lớp ngay trong ứng dụng. Khi gỡ ứng dụng, mọi thông tin đều bị xóa.",
                "Thông tin này không nằm trong bản sao lưu iCloud hay Google. Trước khi đổi điện thoại, hãy sao lưu trong Cài đặt."]),
              ("Quyền của bạn", ["Bạn có thể yêu cầu xem, sửa hoặc xóa các email đã gửi cho chúng tôi qua " + M + ". Chúng tôi trả lời trong thời hạn mà pháp luật nơi bạn sống quy định. Vì chúng tôi không giữ thông tin học sinh, các yêu cầu đó cần gửi đến giáo viên hoặc nhà trường."]),
              ("Trẻ em", ["Gradika dành cho giáo viên, không hướng đến trẻ em."]),
              ("Thay đổi", ["Nếu cách ứng dụng xử lý dữ liệu thay đổi, chúng tôi sẽ cập nhật trang này và ngày ở trên."])],
        "t": [("Ứng dụng", ["Gradika giúp bạn tạo phiếu thi và đọc phiếu đã tô bằng điện thoại. Ứng dụng do IDL Dynamics cung cấp. Khi sử dụng, bạn đồng ý với các điều khoản này."]),
              ("Kiểm tra kết quả", ["Ánh sáng, chất lượng in và cách tô ảnh hưởng đến việc đọc, nên có thể xảy ra sai sót. Hãy trả lời những ô mà ứng dụng hỏi và so sánh vài phiếu bằng tay trước khi ghi điểm. Quyết định về điểm là của bạn."]),
              ("Thông tin và bản sao lưu", ["Những gì bạn nhập nằm trên điện thoại; chúng tôi không có bản sao. Nếu mất điện thoại hoặc gỡ ứng dụng, chúng tôi không thể khôi phục. Hãy sao lưu thường xuyên."]),
              ("Sử dụng", ["Bạn có thể dùng ứng dụng cho lớp và trường của mình, và in phiếu của bạn với số lượng tùy ý. Bạn không được sao chép để bán ứng dụng, hoặc dùng ứng dụng để xử lý thông tin của người khác khi chưa được phép."]),
              ("Giá", ["Phiên bản hiện tại không thu tiền. Nếu sau này có lựa chọn trả phí, giá và điều kiện sẽ hiển thị trong ứng dụng trước khi bạn mua. Bạn không bị tính phí nếu chưa đồng ý."]),
              ("Không liên kết với cơ quan nhà nước", ["Gradika là ứng dụng độc lập, không đại diện cho bất kỳ bộ, trường học hay cơ quan khảo thí nào."]),
              ("Trách nhiệm", ["Chúng tôi cố gắng để ứng dụng hoạt động tốt nhưng không thể cam kết ứng dụng luôn sẵn sàng hoặc không có lỗi. Trong phạm vi pháp luật cho phép, chúng tôi không chịu trách nhiệm về thiệt hại gián tiếp. Quyền của bạn với tư cách người tiêu dùng theo pháp luật vẫn được giữ nguyên."]),
              ("App Store", ["Nếu bạn tải ứng dụng từ App Store, " + E("thỏa thuận cấp phép tiêu chuẩn của Apple") + " cũng được áp dụng."]),
              ("Luật áp dụng và liên hệ", ["Áp dụng pháp luật của Cộng hòa Thổ Nhĩ Kỳ, không ảnh hưởng đến các quyền bắt buộc của người tiêu dùng tại nơi bạn sống. Câu hỏi: " + M])],
    },
}

STIL = """
:root{color-scheme:light dark;--ana:#0F6B57;--zemin:#F6F8F7;--kart:#fff;--yazi:#17211E;--soluk:#55625E;--cizgi:#DDE5E2}
@media (prefers-color-scheme:dark){:root{--ana:#7FD6BD;--zemin:#0F1513;--kart:#18201D;--yazi:#E9F0ED;--soluk:#A6B4AF;--cizgi:#2B3733}}
*{box-sizing:border-box}
body{margin:0;background:var(--zemin);color:var(--yazi);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
main{max-width:680px;margin:0 auto;padding:40px 20px 64px}
header a{display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:18px;color:var(--yazi);text-decoration:none}
header img{width:36px;height:36px;border-radius:8px}
h1{font-size:30px;line-height:1.2;margin:28px 0 8px;text-wrap:balance}
h2{font-size:18px;margin:32px 0 6px}
p{margin:0 0 10px}ul{margin:0 0 10px;padding-left:22px}
.soluk{color:var(--soluk)}
.ozet{background:var(--kart);border:1px solid var(--cizgi);border-radius:12px;padding:16px 20px;margin:24px 0}
.ozet ul{margin:6px 0 0}
a{color:var(--ana)}a:focus-visible{outline:2px solid var(--ana);outline-offset:3px}
footer{border-top:1px solid var(--cizgi);margin-top:48px;padding-top:20px;font-size:14px;color:var(--soluk)}
nav{display:flex;flex-wrap:wrap;gap:4px 18px;margin-bottom:12px}nav a{padding:6px 0}
""".strip()


def _govde(parcalar):
    return "\n".join("<ul>" + "".join(f"<li>{x}</li>" for x in p) + "</ul>" if isinstance(p, list) else f"<p>{p}</p>" for p in parcalar)


def sayfa(dil, tur):
    """Saf: dil + tür (index|privacy|terms) → tam HTML."""
    m = METIN[dil]
    uc = "" if tur == "index" else tur
    baslik = {"index": f"Gradika · {m['baslik']}", "privacy": f"{m['gizlilik']} · Gradika", "terms": f"{m['kosullar']} · Gradika"}[tur]
    if tur == "index":
        ic = f"<h1>{m['baslik']}</h1>\n<p class=\"soluk\">{m['slogan']}</p>\n"
        ic += "\n".join(f"<h2>{a}</h2>\n<p>{b}</p>" for a, b in m["ozellik"]) + f"\n<p class=\"ozet\">{m['yakinda']}</p>"
    else:
        ad, bol = (m["gizlilik"], m["p"]) if tur == "privacy" else (m["kosullar"], m["t"])
        ic = f"<h1>{ad}</h1>\n<p class=\"soluk\">{m['tarih']}</p>\n"
        if tur == "privacy":
            ic += f"<div class=\"ozet\"><strong>{m['kisaca']}</strong>{_govde([m['ozet']])}</div>\n"
        ic += "\n".join(f"<h2>{i}. {a}</h2>\n{_govde(b)}" for i, (a, b) in enumerate(bol, 1))
    diller = " ".join(f'<a href="/gradika/{d}/{uc}" lang="{d}" hreflang="{d}">{METIN[d]["ad"]}</a>' for d in METIN if d != dil)
    alt = "\n".join(f'<link rel="alternate" hreflang="{d}" href="{SITE}/{d}/{uc}">' for d in METIN)
    return f"""<!DOCTYPE html>
<html lang="{'pt-BR' if dil == 'pt' else dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{baslik}</title>
<meta name="description" content="{html.escape(m['slogan'])}">
<link rel="canonical" href="{SITE}/{dil}/{uc}">
{alt}
<link rel="alternate" hreflang="x-default" href="{SITE}/en/{uc}">
<link rel="icon" href="/gradika/simge.png">
<style>
{STIL}
</style>
</head>
<body>
<main>
<header><a href="/gradika/{dil}/"><img src="/gradika/simge.png" alt="" width="36" height="36">Gradika</a></header>
{ic}
<footer>
<nav><a href="/gradika/{dil}/privacy">{m['gizlilik']}</a> <a href="/gradika/{dil}/terms">{m['kosullar']}</a> <a href="mailto:{POSTA}">{POSTA}</a></nav>
<nav>{diller}</nav>
© 2026 IDL Dynamics
</footer>
</main>
</body>
</html>
"""


def dosyalar():
    d = {f"gradika/{dil}/{tur}.html": sayfa(dil, tur) for dil in METIN for tur in ("index", "privacy", "terms")}
    d["gradika/index.html"] = sayfa("en", "index")
    return d


def sitemap(eski):
    """Saf: site haritasına eksik Gradika adreslerini ekler; yinelenince aynı sonuç."""
    ek = [f"{SITE}/{dil}/{uc}" for dil in METIN for uc in ("", "privacy", "terms")]
    yeni = "".join(f"  <url><loc>{u}</loc><lastmod>{TARIH}</lastmod></url>\n" for u in ek if f"<loc>{u}</loc>" not in eski)
    return eski.replace("</urlset>", yeni + "</urlset>")


def main():
    hedef = dosyalar()
    hedef["sitemap.xml"] = sitemap((KOK / "sitemap.xml").read_text())
    fark = [y for y, s in hedef.items() if not (KOK / y).exists() or (KOK / y).read_text() != s]
    if "--denetle" in sys.argv:
        print("✗ üretilmemiş: " + ", ".join(fark) if fark else f"✓ {len(hedef)} dosya güncel")
        return 1 if fark else 0
    for y in fark:
        (KOK / y).parent.mkdir(parents=True, exist_ok=True)
        (KOK / y).write_text(hedef[y])
    print(f"✓ {len(fark)} dosya yazıldı")
    return 0


if __name__ == "__main__":
    sys.exit(main())
