---
title: Geçici bir ses dosyası kaybolduğunda
description: Inkisle artık geçici ses dosyalarını çalmadan önce kontrol ediyor ve gerektiğinde eksik dosyayı yeniden oluşturuyor.
slug: when-a-temporary-sound-file-disappears
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, oyun sesi, ses efektleri, deniz ambiyansı, geçici dosyalar
image_alt: Bir ok, noktalı bir dosya taslağından içinde dalga biçimi olan düz çizgili bir dosya simgesine uzanıyor.
copy_review: iris 2026-11-29
published: 2026-11-30T17:15+09:00
---

Inkisle ses efektlerini ve deniz ambiyansını geçici WAV dosyalarından çalıyor. Oyun önceden dosyayı nereye yazdığını hatırlıyor ve aynı yolu yeniden kullanıyordu. Oyun çalışırken dosya kaybolursa kaydedilen yol hâlâ aynı yeri gösteriyordu, ancak bir sonraki çalma işlemi başarısız olabiliyordu.

Inkisle’ı iOS için geliştiriyoruz.

## Çalmadan önce dosyayı aramak

Oyun bir yolu yeniden kullanmadan önce artık dosyanın hâlâ orada olup olmadığını kontrol ediyor. Dosya yoksa onu yeniden yazıyor. Deniz ambiyansı da döngünün her yeni turunda aynı kontrolden geçiyor. Dosya kaybolduktan sonra aynı efekt için iki istek eşzamanlı gelirse dosya yalnızca bir kez yeniden yazılıyor.

## Bir dosyayı bilerek silmek

Testlerde bir efekt dosyasını sildik ve sonraki isteğin dosyayı yeniden oluşturup bir test oynatıcısına ilettiğini kontrol ettik. Deniz ambiyansı dosyasını da iki tur arasında silip sonraki turu kontrol ettik. Testler dosyanın geri getirilmesini ve oynatıcıya gönderilen istekleri kapsıyor. Bunun bir telefonda ne sıklıkta yaşandığı ve ses geri geldiğinde nasıl duyulduğu cihazda ayrıca kontrol edilmeli.

## Sıkça sorulan sorular (FAQ)

### Oyun eksik bir ses dosyasını ne zaman yeniden yazıyor?

Bir efekt ya da deniz ambiyansının yeni bir turu dosyaya ihtiyaç duyduğunda yeniden yazıyor.

### Testlerde ne kontrol edildi?

Dosyanın yeniden oluşturulduğu ve sonraki isteğin test oynatıcısına ulaştığı kontrol edildi.
