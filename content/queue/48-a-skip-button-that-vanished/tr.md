---
title: Kaybolan bir atla düğmesi
description: Girişin parlak gündüz göğünde Inkisle'ın atla düğmesi karardı ve hız çizgilerinin ardında kayboldu. Ona sabit açık-üstü-koyu renkler ve günün beş vaktini kontrol eden bir test verdik.
slug: a-skip-button-that-vanished
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, giriş, atla düğmesi, karşıtlık, arayüz
image_alt: Parlak gündüz göğü olan bir telefon çerçevesi, üzerinden geçen hız çizgileri ve alt köşede üzerlerinde okunur kalan küçük net bir düğme.
copy_review: quill 2026-12-11
---

Inkisle girişi açılışta kısa bir gök gösterir ve az sonra bir köşede atla düğmesi belirir. Bu düğme yazısını ve zeminini girişin kullandığı aynı gök paletinden alıyordu — etiket için paletin başlık rengi, zemin için aynı rengin düşük opaklığı. Inkisle'ı iOS için geliştiriyoruz.

Bu çoğu gökte işe yarıyordu. Ancak parlak gündüz paletinde başlık rengi koyudur, bu yüzden düğme neredeyse saydam bir levha üzerinde koyu yazıya dönüştü. Girişin hız çizgileri tam oradan geçiyordu ve etiket onların içine gömüldü. Düğme hâlâ oradaydı ve hâlâ dokunulabiliyordu; yalnızca görünmez olmuştu.

Düzeltme, düğmenin palette hiç uymamasını sağlar. Etiketi artık gölgeli, 15 punto ve kalın sabit beyazdır; levhası yüzde 70 siyahtır ve ince beyaz bir kenar tutar. Dokunma alanı en az 88'e 48 mantıksal pikseldir, yığının en üstünde durur ve alt köşede küçük bir boşlukla güvenli alan içinde kalır. Bunların hiçbiri günün saatine göre değişmez.

Bir widget testi artık düğmeyi günün beş vaktinde — şafak, sabah, gündüz, alacakaranlık ve gece — kontrol eder. Her biri için etiketin koyu üstünde açık olduğunu, kenar ve boyutun doğru olduğunu, düğmenin en üst katman olduğunu ve ekranda kaldığını doğrular. Test eski gündüz paleti kodunda başarısız oluyordu ve şimdi geçiyor.

## Sık sorulan sorular

### Girişin atla düğmesi neden kayboldu?

Gök paletinin başlık rengini kullanıyordu; bu renk parlak gündüz göğünde koyudur, bu yüzden etiket zeminin ve arkadaki hız çizgilerinin içine gömüldü.

### Düzeltme günün saatine bağlı mı?

Hayır. Düğme artık sabit açık-üstü-koyu renkler kullanıyor, yani günün her saatinde aynı görünüyor.
