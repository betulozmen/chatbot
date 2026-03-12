from nltk.chat.util import Chat, reflections

pairs = [
    # Selamlaşma
    [
        r"(merhaba|selam|hey|günaydın|iyi günler|iyi akşamlar|iyi geceler)(.*)",
        ["Merhaba! Kartela Fincan'a hoş geldiniz. Size nasıl yardımcı olabilirim?",
         "Selam! Kartela Fincan'a hoş geldiniz. Nasıl yardımcı olabilirim?"]
    ],

    # Bot hakkında
    [
        r"(.*)(kimsin|sen kimsin|adın ne|kimle görüşüyorum)(.*)",
        ["Ben Kartela Fincan'ın sanal asistanıyım! Ürünler, kargo, iade ve destek konularında size yardımcı olabilirim. Hangi konuda yardımcı olmamı istersiniz?"]
    ],

    # Ürünler
    [
        r"(.*)(ürün|ürünler|ne satıyorsunuz|ne var|fincan|fincanlar|fincan seti)(.*)",
        ["Fincan olarak özel tasarım fincanlarımız,  kendiniz özelleştirebildiğiniz fincanlar ve hediye setleri sunuyoruz. Detaylı bilgi için web sitemizi inceleyebilirsiniz."]
    ],
    [
        r"(.*)(fiyat|fiyatlar|ne kadar|kaç lira|kaç TL|ücret)(.*)",
        ["Ürün fiyatlarımız 250 TL ile 1500 TL arasında değişmektedir. 1000 TL ve üzeri alışverişlerde kargo ücretsizdir. 1000 TL altı siparişlerde 49 TL kargo ücreti uygulanmaktadır. Güncel fiyatlar web sitemizden ürünlerimizi inceleyebilirsiniz."]
    ],

    # Kargo ve teslimat
    [
        r"(.*)(kargo|teslimat|gönderim|ne zaman gelir|kaç günde)(.*)",
        ["Siparişleriniz 1-3 iş günü içinde kargoya verilmektedir. Türkiye genelinde ortalama teslimat süresi 2-4 iş günüdür. 1000 TL ve üzeri alışverişlerde kargo ücretsizdir. 1000 TL altı siparişlerde 49 TL kargo ücreti uygulanmaktadır."]
    ],
    [
        r"(.*)(takip|sipariş|siparişim nerede)(.*)",
        ["Kargo takibi için sipariş onay e-postanızdaki takip numarasını kullanabilirsiniz. Yardım için kartela@fincan.com adresine yazabilirsiniz."]
    ],
    [
        r"(.*)(yurt dışı|uluslararası|international)(.*)",
        ["Şu an için yalnızca Türkiye içi kargo hizmeti sunmaktayız. Yurt dışı gönderim için kartela@fincan.com adresine yazabilirsiniz."]
    ],

    # İade ve değişim
    [
        r"(.*)(çatlak|kırık|çatlamış|kırılmış|hasarlı|hasar|bozuk|eksik)(.*)",
        ["Yaşadığınız sorun için üzgünüz! Hasarlı veya eksik ürün durumunda lütfen kartela@fincan.com adresine fotoğraf ile birlikte yazın, en kısa sürede çözüm üretelim."]
    ],
    [
        r"(.*)(iade|geri iade|para iadesi)(.*)",
        ["Ürünlerimiz için teslimattan itibaren 7 gün içinde iade talebinde bulunabilirsiniz. İade işleminiz için kartela@fincan.com adresine ulaşabilirsiniz."]
    ],
    [
        r"(.*)(değişim|değiştirmek istiyorum)(.*)",
        ["Teslimattan itibaren 14 gün içinde değişim talebinde bulunabilirsiniz. Ürünün kullanılmamış ve orijinal ambalajında olması gerekmektedir. Değişim işleminiz için kartela@fincan.com adresine ulaşabilirsiniz."]
    ],

    # İletişim ve destek
    [
        r"(.*)(iletişim|ulaşmak|telefon|e-posta|mail|görüşme)(.*)",
        ["Bize şu kanallardan ulaşabilirsiniz:\nE-posta: kartela@fincan.com\nTelefon: 0850 123 45 67\nÇalışma saatlerimiz: Hafta içi 09:00 - 18:00"]
    ],
    [
        r"(.*)(şikayet|memnun değilim|sorun|problem|yardım)(.*)",
        ["Yaşadığınız sorun için üzgünüz. Sorununuzu daha detaylı açıklayabilir misiniz? Ya da dilerseniz kartela@fincan.com adresine yazın, en kısa sürede size dönelim."]
    ],

    # Teşekkür ve veda
    [
        r"(teşekkür|teşekkürler|sağ ol|sağol|eyvallah)(.*)",
        ["Rica ederiz! Başka bir sorunuz olursa buradayım. Görüşmeyi sonlandırmak için 'hoşçakal' yazabilirisiniz.",
         "Ne demek, memnuniyetle! Başka nasıl yardımcı olabilirim?"]
    ],
    [
        r"(görüşürüz|hoşça kal|bay bay|çıkış|quit|bay)(.*)",
        ["Görüşürüz! Kartela Fincan'ı tercih ettiğiniz için teşekkür ederiz. Görüşmeyi sonlandırmak için 'hoşçakal' yazabilirisiniz.", "Hoşça kalın! Tekrar bekleriz. Görüşmeyi sonlandırmak için 'hoşçakal' yazabilirsiniz."]
    ],

    [
        r"hoşçakal(.*)",
        ["Görüşürüz! Kartela Fincan'ı tercih ettiğiniz için teşekkür ederiz.",
         "Hoşça kalın! Tekrar bekleriz."]
    ],

    # Varsayılan cevap
    [
        r"(.*)",
        ["Anlayamadım, biraz daha açıklar mısınız? Ya da kartela@fincan.com adresine yazabilirsiniz. Görüşmeyi sonlandırmak için 'hoşçakal' yazabilirsiniz.",
         "Bu konuda size yardımcı olamıyorum. Daha detaylı açıklayabilir ya da detaylı destek için kartela@fincan.com adresine ulaşabilirsiniz. Görüşmeyi sonlandırmak için 'hoşçakal' yazabilirsiniz."]
    ],
]

# Sohbet başlangıç mesajı
print("Merhaba! Ben Kartela Fincan'ın sanal asistanıyım.\nSize nasıl yardımcı olabilirim?\nGörüşmeden çıkmak için 'hoşçakal' yazabilirsiniz.")

chat = Chat(pairs, reflections)
chat.converse(quit="hoşçakal")