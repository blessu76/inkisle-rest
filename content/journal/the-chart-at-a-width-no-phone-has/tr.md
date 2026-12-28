---
title: Hiçbir telefonun sahip olmadığı bir genişlikte harita
description: Inkisle'ın web sürümü de yatay modu da yok, bu yüzden haritasının çok geniş bir ekranda nasıl davrandığını görmek için onu bir testte 1280 pikselde çizip sayıları okuduk. Kod değişmedi; bir test eklendi.
slug: the-chart-at-a-width-no-phone-has
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, deniz haritası, yerleşim, testler, geniş ekranlar
image_alt: Tek sıra hâlinde yayılmış ada biçimleri olan geniş bir harita ve iki yanında kesik çizgili bir kenar çizgisi.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

Inkisle'ın deniz haritası, tek elle dik tutulan bir telefon için yapıldı ve uygulama da yalnızca bu biçimde çıkıyor: web sürümü yok, yatay mod yok. Bu yüzden haritanın çok geniş bir ekranda nasıl görüneceği sorusu geldiğinde her zamanki araçlar işe yaramadı — onu açacak bir pencere yoktu. Yanıtı, haritayı bir testte 1280 piksel genişlikte çizip sayıları okuyarak verdik. Inkisle iOS için geliştiriliyor.

## Neden bir test

Bir test, bir ekranı her boyutta yerleştirebilir; desteklenen bir cihazın sahip olmadığı bir boyutta bile. Haritayı 1280'e 900 mantıksal piksel olarak koyduk, on dört denizin tümü tamamlanmış bir kaydı yükledik ve etiketler için yuvarlak kalın bir yazı tipi kullandık. O genişlik herhangi bir telefondan ve alışıldığı gibi tutulan bir tabletten daha geniş olduğundan, yerleşimi gerçek bir cihazdan daha çok zorlar. Aynı test haritayı 768 pikselde de çalıştırıyor, böylece ikisi yan yana denetleniyor.

## Ne gördük

İki şey, ikisi de geniş durumla ilgili.

- **Düğümler içeride kalıyor.** Harita aşamalarını sabit dikey aralıklı satırlar hâlinde dizer, bu yüzden onları yana yaymak ne üst üste bindiriyor ne de kesiyor. Sayısal bir denetim, her düğümün merkezinin ve dokunma alanının hem 1280'de hem 768'de sol ve sağ kenarların içinde kaldığını doğruluyor.
- **Düğümler yayılıyor, çarpışmıyor.** Satırlar arası boşluk değişmediği için geniş bir ekran aynı yerleşime yalnızca yanlarda daha çok yer veriyor. Geniş görüntüde hiçbir şey üst üste binmedi ya da kesilmedi.

## Ne ekledik

Üç denetimli küçük bir test dosyası — yukarıdaki iki sayısal sınır denetimi ve tüm haritayı 1280'de çizen, her düğümün beyaz olmayan bir renkte çizildiğini ve hiçbir şeyin hata atmadığını doğrulayan bir çizim. Kayıtlı bir görüntüyle gözle karşılaştırma yok, çünkü sabit bir görseli olmayan bir yerleşim için tek bir sayı kümesi yeterli. Bunun için oyun kodunda hiçbir şey değişmedi, yani değişiklik yalnızca bir test.

## Doğrulamadığımız şeyler

Testin yazı tipi bir blok, bu yüzden görüntüde Korece ve diğer Latin olmayan etiketler dolu biçimler olarak görünüyor; sayılar ve Latin harfleri gerçek yazı tipi. O çizim bir test, gerçek bir pencere değil ve haritayı bu genişlikte gerçek bir tablette ya da telefonda açmadık. Bu denetimler günlük kapıya da eklenmiyor — test ortamında en ağır durumlar ancak istendiğinde çalışır, bu yüzden biri onları çalıştırmazsa çok geniş yerleşimde bir gerileme yine sızabilir.

## Sık sorulan sorular

### Inkisle'ın haritası geniş bir ekranda çalışıyor mu?

Bir testte yerleşimi yanlara yayılıyor ve çok geniş bir ekranda kenarların içinde kalıyor, ancak Inkisle dik tutulan telefonlar için çıkıyor; yatay modu da web sürümü de yok.

### Bu oyun kodunu değiştirdi mi?

Hayır. Haritayı 1280 ve 768 pikselde çizen bir test ekledi; oyunun kendisine dokunulmadı.
