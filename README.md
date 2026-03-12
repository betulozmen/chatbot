# Kartela Fincan Chatbot

Bu proje, Kartela Fincan e-ticaret sitesi için Python'un NLTK kütüphanesi kullanılarak geliştirilmiş bir müşteri hizmetleri chatbotudur. Müşterilerin ürünler, kargo, iade ve iletişim gibi sık sorulan sorularına otomatik yanıt verir.

## Özellikler

- Ürünler ve fiyatlar hakkında bilgi verir.
- Kargo ve teslimat süreçleri hakkında bilgi verir.
- İade ve değişim koşullarını açıklar.
- İletişim bilgilerini paylaşır.
- Hasarlı veya eksik ürün durumlarında yönlendirme yapar.

## Kullanılan Kütüphane

- [NLTK](https://www.nltk.org/) – Doğal dil işleme ve regex tabanlı sohbet motoru

## Kurulum

```bash
pip install nltk
```

## Kullanım

```bash
python chatbot.py
```

Chatbot başladığında Türkçe sorularınızı yazabilirsiniz. Görüşmeyi sonlandırmak için `hoşçakal` yazmanız yeterlidir.

## Notlar

- Chatbot regex tabanlı çalışmaktadır, yapay zeka tabanlı değildir.
- NLTK'nın `Chat` sınıfı kullanıcı girdisini otomatik olarak küçük harfe çevirdiği için büyük/küçük harf farkı gözetilmez.