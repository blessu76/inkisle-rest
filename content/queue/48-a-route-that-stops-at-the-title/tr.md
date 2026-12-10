---
title: Başlıkta duran bir rota
description: Deniz haritasında bir rota çizgisi bölgenin başlığından geçiyordu. Kelimelerin hemen öncesinde kopacak şekilde kısalttık.
slug: a-route-that-stops-at-the-title
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, deniz haritası, çizim, arayüz
image_alt: Bir adadan yükselen noktalı rota çizgisi bir başlığın hemen önünde duruyor, sonra üstünde yeniden beliriyor.
copy_review: quill 2026-12-08
---

Inkisle haritasında her bölgenin tepesinde bir başlık vardır ve noktalı bir rota çizgisi bölgeden çıkıp bir sonrakine uzanır. Bazı bölgelerde rota dümdüz yukarı başlıktan geçiyordu, bu yüzden noktalar kelimeleri kesiyordu. Başlığı çizginin üstüne çiziyorduk ama başlığın arka planı yoktu, dolayısıyla çizgi harflerin arasından görünüyordu. Inkisle'ı iOS için geliştiriyoruz.

Düzeltme, başlığı haritanın kullandığı aynı metin stili, metin ölçeği ve genişlikle ölçer, sonra rotayı ayrı bir katmana çizip tam o şekli yumuşak bir kenarla oradan siler. Adalar el değmemiş kalır ve rota artık başlığın hemen öncesinde kopup üstünde devam eder. Bir bölgenin hikâye kartı açıkken ve başlık gizliyken, o kesik de çizilmez.

Bir test her bölgeyi 320, 375 ve 440 mantıksal piksel telefon genişliklerinde Korece ve İngilizce çizer. Rota bir başlığın altından geçtiğinde, aynı noktayı iki kez çizer — bir kez rota gizliyken, bir kez görünürken — ve başlığın altındaki pikseller eşleşmelidir. Test eski kodda başarısız oluyordu ve şimdi geçiyor; ilgili sekiz harita testi de geçmeye devam ediyor.

## Sık sorulan sorular

### Rota neden başlıktan geçiyordu?

Başlık çizginin üstüne çiziliyordu ama arka planı yoktu, bu yüzden noktalar harflerin arasından görünüyordu.

### Şimdi nasıl düzeltildi?

Rota kendi katmanına çizilir ve başlığın şekli o katmandan yumuşak bir kenarla çıkarılır.
