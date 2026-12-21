---
title: Yeni bir Flutter'a tek kapıdan geçmek
description: Inkisle paylaşılan bir uygulama kiti üzerinde çalışır. Araç zinciri Flutter 3.50.1'e geçince yükseltip umut etmedik. Tek bir kabul kapısı koyduk ve kit değişikliğini onunla birlikte taşıdık.
slug: moving-to-flutter-3-50-in-one-gate
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, Flutter, uygulama kiti, yükseltme, testler
image_alt: Üst üste iki kâğıt, alttaki eski bir sürüm adıyla etiketli, ve ikisini birden kesen tek bir kalın kapı çizgisi.
copy_review: quill 2026-12-11
---

Inkisle tek başına duran bir kod tabanı değil. Oyun, birkaç uygulamanın kullandığı paylaşılan bir uygulama kitinin üzerinde, kit ise Flutter'ın üzerinde durur. Araç zinciri hareket edince üstündeki her şey de hareket eder ve riskli kısım asla sürüm numarası değildir — altında sessizce değişen şeydir. Inkisle'ı iOS ve Android için geliştiriyoruz.

Bu yüzden iki geçişi tek tek yapmak yerine birbirine bağladık. Flutter 3.50.1 yükseltmesi ile bir kit değişikliği tek bir kabul ölçütü setine bağlandı: yeşil kapı geçer, takma ad sayfası hem açık hem koyu görünümde doğru görünür, bir derleme eski bir derlemenin kaydını ilerleme kaybetmeden üzerine yazar ve Android yayın paketi nokta dosyaları denetimini geçer. Tek liste, bir kez denetlenir; iki geçişten biri tamam sayılmadan önce.

Tahminden değil, bilinen iki durumdan başladık. Bir dal daha eski çiftti — kit 0.5.0 üzerinde derleme 24. Diğer dal, iCloud ve Game Center taşıyan daha yeni kit üzerinde bir TestFlight turunu zaten geçmiş derlemeydi. Aralarında seçim yapmak asıl karardır; sürüm numaraları onu yalnızca betimler.

## Kapının gerçekte yakaladığı şey

İlk turda adayı Dart analizini çalıştırarak ve 375 punto bir iPhone simülatörü için derleyerek doğruladık; orada bir takma ad ve bire bir kaydı kaydedip geri okuduk. Bir sürüm yükseltmesinin sessizce bozmaya meyilli olduğu tam da bu tür bir denetimdir — derleme değil, küçük hatırlanan şeyler. Tek bir kapının anlamı, hatanın günler sonra açılmayan bir kayıt olarak yüzeye çıkması yerine tek bir yerde, tek bir anda bulunmasıdır.

Bunu denetim hâlâ çalışırken yazıyoruz, o yüzden açık söylüyoruz: ölçütler konuldu, ilk turlar yeşil ve son iki madde — kaydın üzerine yazma durumu ile Android paket denetimi — bitmiş demeden önce doğrulanmalı. Kanıtlamayı bitirmediğimiz bir sürümü duyurmaktansa kapıyı olduğu gibi yayımlamayı tercih ederiz.

## FAQ

### Flutter ile kit neden birlikte yükseltiliyor?

Çünkü risk sürüm numarasında değil, altında değişen şeydedir. Tek bir kabul kapısı iki geçişi birden kapsar.

### Kapı neyi denetler?

Yeşil kapıyı, takma ad sayfasının açık ve koyu görünümünü, eski bir kaydın yeni bir derlemeye dayanıp dayanmadığını ve Android paketinin nokta dosyası denetimini.
