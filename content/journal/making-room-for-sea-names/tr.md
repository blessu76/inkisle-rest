---
title: Deniz adlarına yer açmak
description: Dar haritalarda noktalı rota bazı deniz adlarının harf aralarından görünüyordu. Rota artık başlığın boyutuna göre bir boşluk bırakıyor.
slug: making-room-for-sea-names
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, deniz haritası, harita tasarımı, deniz adları, çizim
image_alt: İki ada işaretini birbirine bağlayan noktalı rota, deniz başlığını temsil eden çizgilerin çevresinde kesiliyor.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

Inkisle’ın deniz haritasında bir rota, bölümleri birbirine bağlar. Ekran daraldığında bir denizden çıkan rota bazen denizin adının tam arkasından geçer. Yazı zaten rotanın üzerinde çiziliyordu ama noktalar harflerin arasından hâlâ görünüyordu.

Inkisle’ı iOS için geliştiriyoruz.

## Başlığa göre ayarlanan boşluk

Harita, başlığı çizerken kullandığı yazı stilini, ölçeği ve kullanılabilir genişliği ölçümde de kullanır. Rota katmanında bu alanın kenarları yumuşatılarak boş bırakılır. Adalar ve su burada görünmeye devam eder, rota ise başlığın öbür yanında sürer.

## Arada kalan pikselleri aramak

Bir widget testinde haritanın aynı kısmını önce düz, sonra noktalı bir rotayla çizdik. Rotanın geçeceği yerde, başlığın altındaki pikselleri karşılaştırdık. Test, Korece ve İngilizce için 320, 375 ve 440 piksel genişlikleri kapsıyor. Test düzenindeki çizimi kontrol ediyor. Haritayı elde tutulan bir telefonda okumak ayrı bir kontrol gerektiriyor.

## Sıkça sorulan sorular (FAQ)

### Deniz haritasında ne değişiyor?

Rota, deniz başlığının çevresinde bir boşluk bırakıyor. Adalar ve su orada görünmeye devam ediyor.

### Widget testi hangi genişlikleri kontrol etti?

Korece ve İngilizce için 320, 375 ve 440 piksel genişlikleri kontrol edildi.
