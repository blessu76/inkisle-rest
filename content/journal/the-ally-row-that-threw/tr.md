---
title: Son denizde hata veren müttefik satırı
description: Inkisle'ın 30. bölümü ittifakları ekliyor. Yeni bölümler ana hatta katılınca, müttefiklerini listeleyen küçük bir satır oyuncunun tarafını yanlış biçimde aradı ve ilk karede hata verdi. İşte tek satırlık düzeltme ve neden yeşil bir test kapısını geçtiği.
slug: the-ally-row-that-threw
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, ittifak, hata, motor, test
image_alt: Kısa düz bir çizgiyle bağlanmış iki dost ada biçimi ve üstlerinde küçük bir ipucu işareti.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

30. bölüm, Inkisle'ın ittifakları tanıttığı bölümdür: iki taraf dost olunca adaları tek taraf sayılır ve bir aşama tahtanın yarısını tutarak kazanılabilir. Yeni bölümleri ana hatta taşımak, ittifakları oyunun var olan parçalarından geçirmek demekti ve o parçalardan biri kırıldı. Inkisle iOS için geliştirilmektedir.

## Ne kırıldı

Savaş ekranı, hangi tarafların dost olduğunu gösteren küçük bir satır tutar. Bir koltuğun satırını doldurmak için o koltuğun takımını arar. Koltuklar birden numaralanır ve birinci koltuk oyuncudur. Diğer her koltuk için arama bilgisayar oyuncuları listesini tarar, ama birinci koltuğun arkasında bir bilgisayar oyuncusu yoktur, bu yüzden birinci koltuğun takımını her zamanki gibi sormak hiçbir şey bulamadı ve bir tahtanın çizildiği ilk karede hata verdi. Bölümün aşamaları kendi dalında kurulmuş ve orada denetlenmişti, ama paylaşılan ekranla birleşme boşluğu açığa çıkardı.

## Düzeltme

Tek satır. Artık bilgisayar oyuncularını aramadan önce kod, koltuğun oyuncunun olup olmadığını denetliyor: öyleyse doğrudan oyuncunun takımını döndürüyor ve yalnızca değilse bilgisayar oyuncularını arıyor. Harita ve iki oyunculu kurallar dokunulmadan kalıyor ve eski bölümler davranışını koruyor.

## Neden yeşil bir kapı yakalamadı

İşte dürüst olunacak kısım. Ekibin, bölümün kendi dalında ve birleşik hatta yeniden geçen yeşil bir test kapısı vardı, yine de hata paylaşılan ekrana ulaştı. Kapının yeni bölümler için testleri oyun motorunu doğrudan, yani kurallar ve botlar üzerinden sürdü, ama satırın yaşadığı ekranın çizimi üzerinden sürmedi, bu yüzden hata veren satır hiçbir test tarafından çalıştırılmadı. Bu değişiklikte ona bir ekran testi de eklemedik; düzeltme birleştirme sırasında kodu okumaktan geldi. Bu, kapının koruduğunun gerçek sınırıdır: kuralları ve dengeyi iyi kapsar, ekranları daha az.

## Doğrulamadığımız şeyler

Düzeltme, birleşik hattın derlenmesi ve kural testlerinin geçmesiyle doğrulandı, 30. bölümü telefonda açarak değil. Özgün hatayı yakalayacak bir test de eklemedik, bu yüzden aynı hata sınıfı bir ekran yolundan yine sızabilir. Kapının artık bunu kapsadığını söylemek yerine buraya not düşüyoruz.

## SSS

### Inkisle'ın 30. bölümündeki hataya ne sebep oldu?

Savaş ekranındaki bir satır, oyuncunun takımını bir bilgisayar oyuncusununkiyle aynı biçimde aradı ve oyuncunun arkasında bir bilgisayar oyuncusu yok, bu yüzden ilk karede hata verdi.

### Bir test yakaladı mı?

Hayır. Bölümün kuralları test edildi, ama hatanın yaşadığı ekran satırı bir test tarafından sürülmedi, bu yüzden yeşil bir kapı onu birleşik hatta geçirdi.
