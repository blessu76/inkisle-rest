---
title: Android'de henüz bulut yok
description: iOS'ta Inkisle ilerlemeyi iCloud'da tutar. Android'de aynı kod yalnızca cihaza düşer ve paylaşılan kit Android yolu kazanana kadar sıralama gizli kalır.
slug: no-cloud-on-android-yet
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, sıralama
image_alt: Biri buluta bağlı, diğeri tek başına duran iki telefon ana hattı; yanında boş bir skor tablosu çerçevesi.
copy_review: quill 2026-12-11
---

Inkisle ilerlemeyi tek bir paylaşılan kod parçasıyla kaydeder. iOS'ta bu kod oyuna iCloud'a dayanan bir depo verir, böylece ilerleme, dil ve takma ad seçimi ve ücretsiz Ink bakiyesi aynı Apple hesabıyla başka bir cihaza taşınır. Android'de aynı çağrı her şeyi telefonda tutan bir depo döndürür. Inkisle'ı hem iOS hem Android için geliştiriyoruz.

Sıralama da aynı kalıbı izler. iOS skorları Game Center üzerinden gönderir. Android'de kod bir skor alıcısı ister ve hiçbir şey yapmayan bir tane alır; Play Games uygulama kimliği ile tablo kimlikleri hâlâ boştur, bu yüzden sıralama ekranı çalışamayacak bir düğme göstermek yerine gizli kalır.

Bu, yalnızca uygulamada düzeltilecek bir hata değil, bilinçli bir durma noktasıdır. Paylaşılan kit Android yolu kazandığında Android aynı kayıt anahtarlarını ve aynı birleştirme kurallarını yeniden kullanabilir — değerlendirdiğimiz bir seçenek Google Play Games Saved Games, kimse oturum açmadığında veya telefon çevrimdışıyken cihaz deposuna düşerek. Bu henüz kesinleşmedi, değerlendirme aşamasında, ve o zamana kadar Android ilerlemesi cihazda kalır.

## Sık sorulan sorular

### Android'in telefonlar arasında ilerlemeyi taşıması için ne gerekir?

Paylaşılan kitin aynı kayıt anahtarlarını ve birleştirme kurallarını koruyan bir Android bulut yolu olması gerekir; o zamana kadar Android ilerlemeyi yalnızca cihazda tutar.

### Android'de sıralama neden yok?

Play Games uygulama kimliği ve tablo kimlikleri boş, bu yüzden kod ölü bir düğme göstermek yerine o girişi gizler.
