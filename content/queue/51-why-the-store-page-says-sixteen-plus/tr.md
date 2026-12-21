---
title: Mağaza sayfası neden «16 yaş ve üzeri» diyor
description: Inkisle'ın yaş bildirimini 16 yaş ve üzeri olarak belirledik ve kod temelinde uygulamanın neyi topladığını, neyi toplamadığını yazdık. Geliştirici sunucusu, analiz aracı ve reklam SDK'sı yok; tek serbest metin alanı takma ad.
slug: why-the-store-page-says-sixteen-plus
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, yaş sınıflandırması, gizlilik, veri toplama
image_alt: Üzerinde büyük bir 16+ işareti olan bir kâğıt ve yanında hesap, analiz ve reklam yazılı üç küçük boş tepsi.
copy_review: quill 2026-12-11
---

Inkisle adalar ve mürekkep üzerine sakin bir oyun, ama sakinlik bir yaş bildirimini karara bağlamaz. Bir mağaza sayfası oyunun kimin için olduğunu yanıtlamalıdır ve bu yanıt aynı anda birçok ülkenin çocuk gizliliği kurallarına dayanmalıdır. Bildirimi 16 yaş ve üzeri olarak belirledik ve ters yönü gösteren ne varsa temizledik. Inkisle'ı iOS için geliştiriyoruz. Yayında bir mağaza sayfası yok.

Kod tarafında kaldırılacak az şey vardı. Uygulamanın on iki dili hiçbir zaman çocuk, evlat veya aile sözcüklerini kullanmadı, bu yüzden hiçbir ekranın yeniden yazılması gerekmedi — yalnızca yaşı belirten bir satırı her dile ekledik. Mağaza metni ise tersiydi: çocuk kategorisine meyilli bir satır vardı ve bunu, oyunun çocuklar için olmadığını ve çocuk kategorisi seçmediğini açıkça söyleyecek şekilde değiştirdik.

## Uygulama neyi topluyor, neyi toplamıyor

Yanıtları hafızadan değil koddan bakarak yazdık, çünkü mağaza formu bunları evet ya da hayır olarak istiyor. İşlettiğimiz bir sunucuya hiçbir veri ulaşmıyor. Uygulamada hesap yok, oturum açma yok, analiz SDK'sı yok, reklam SDK'sı yok ve çökme SDK'sı yok. Bir izleyicinin peşine düşeceği tanımlayıcılar — reklam kimliği ve çeşitli cihaz kimlikleri — hiç okunmuyor.

Gerçekten var olan ise az. Skor tablosu için yazdığın takma ad, iki ile on iki karakter arası serbest metindir ve cihazda, iCloud açıksa kendi özel iCloud alanında saklanır, bizde değil. iOS'ta skor tablosu Game Center'a yalnızca skoru gönderir; takma ad asla onunla gitmez. Ödemeler ise geldiğinde mağazanın kendisi tarafından işlenir.

## Ardından gelen etiket

Apple ve Google ikisi de «hangi verileri topluyorsun» formunu sorar ve bizim dürüst yanıtımız şudur: neredeyse hiç. Bunu yazmak asıl meseledir — savunabildiğimiz kısa bir liste, savunamadığımız uzun bir paragraftan iyidir. İleride hâlâ bir yaş adımı gerektirebilecek iki yer var: serbest metin takma ad ve site bir gün açarsa yorumlar. Bunları not ettik ve yapmadık. Ayrıca kayda geçirdiğimiz bir açık soru var: takma adın iCloud eşitlemesi ile Game Center skorunun gizlilik etiketlerinde nasıl yanıtlanacağı henüz tam oturmadı ve herhangi bir gönderimden önce mağaza konsollarıyla karşılaştırılması gerekiyor.

## FAQ

### Inkisle verilerimi topluyor mu?

İşlettiğimiz bir sunucuya hiçbir veri gitmiyor. Hesap, analiz veya reklam SDK'sı yok; takma ad cihazında ya da kendi iCloud'unda kalıyor.

### Neden 16 yaş ve üzeri?

Tüm stüdyo için tek bir yaş alt sınırı belirledik ve bunu uygulamaya ve mağaza metnine yazdık, böylece hiçbir ekran oyunun çocuklar için olduğunu ima etmiyor.
