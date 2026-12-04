---
title: Oyun alanı sol kenara ulaştığında
description: Inkisle’ın savaş alanı ekranın kenarına kadar uzanıyor. Parmak oradan sürüklemeye başladığında hareketin nereye gittiğini kontrol ettik.
slug: when-the-board-meets-the-left-edge
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, savaş alanı, kenar hareketi, dokunmatik kontroller
image_alt: Mercan renkli bir ok, telefon çiziminin sol kenarından denizdeki kesik çizgili seçim kutusuna uzanıyor.
copy_review: iris 2026-11-30
published: 2026-12-04T17:35+09:00
---

Inkisle’da savaş sırasında sol kenardan başlayan sürüklemeyi oyun alanının alması gerekiyor. Denediğimiz telefon yerleşimlerinde kenar da oynanabilir alanın bir parçası. Açık sudan sürüklemeye başlayınca adaları çevreleyen bir seçim kutusu çizebilirsiniz. Inkisle’ı iOS için geliştiriyoruz.

Arayüz testlerinde, 375 ve 320 mantıksal piksel genişliğindeki dikey yerleşimlerde deniz haritasından savaşa girdik. Oyun alanının sol kenarında üstten, ortadan ve alttan sürüklemeye başladık. Oyun alanı hareketi aldı ve parmak kalktıktan sonra savaş ekranı açık kaldı. 375 mantıksal piksel genişliğindeki ayrı bir testte, açık sudan başlayan sürüklemenin seçim kutusu çizdiğini de doğruladık.

Test uygulamaya bir geri dönme isteği gönderdiğinde savaş ekranının kapandığını da kontrol ettik. Hareketleri simüle edilmiş dokunuşlarla sınadık. Kenarın bir iPhone’da nasıl tepki verdiğini gerçek cihazda henüz kontrol etmedik.

## FAQ

### Sol kenardaki açık sudan sürüklemeye başlarsam ne olur?

375 mantıksal piksel genişliğindeki testte oyun alanı bir seçim kutusu çizdi ve savaş ekranı açık kaldı.

### Testlerde hangi ekran genişlikleri kullanıldı?

375 ve 320 mantıksal piksel genişliğindeki dikey yerleşimleri kullandık.
