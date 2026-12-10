---
title: Sessiz anahtarını izleyen ses
description: Şirket içi bir istek, Inkisle'ın ses ve titreşim ayarlarının gerçekten işleyip işlemediğini kontrol etmemizi istedi. Yolu baştan sona izledik ve bir hata bulamadık. iPhone'da ses bilerek sessiz anahtarını izler ve titreşimin kendi ayarı yoktur.
slug: sound-follows-the-silent-switch
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, ses, dokunsal geri bildirim, sessiz anahtarı
image_alt: Sessiz anahtarı sessize alınmış bir telefon, yanında üstü çizili küçük bir hoparlör işareti ve yumuşak bir titreşim işareti.
copy_review: quill 2026-12-11
---

Şirket içi bir istek, Inkisle'ın ses ve titreşim ayarlarının gerçekten hoparlöre ve motora ulaşıp ulaşmadığını kontrol etmemizi istedi — ayarlar açık olsa bile bazı oyunlarda hiçbir şey çıkmıyormuş gibi göründüğü notuyla. Bir şeyi değiştirmeden önce Inkisle'daki tüm yolu izledik — ayarlardaki anahtardan, kayıtlı değerden geçerek, sesin çalındığı yere ve titreşimin tetiklendiği yere kadar — ve yol baştan sona sağlamdı. Kodda düzeltilecek bir hata bulamadık. Inkisle'ı iOS için geliştiriyoruz.

iPhone'da ses, ambient ses kategorisini kullanır ve bu bilerek sessiz anahtarını izler: telefon sessizdeyken efektler sessiz kalır. Bu, “sesi açtım ve hiçbir şey duymadım” için en olası yanıt ve bir ürün tercihi, kusur değil. Titreşim, bir ada alındığında tek bir orta düzey dokunuştur, her zaman açıktır, kendi ayarı yoktur — yani Inkisle'da başarısız olabilecek bir titreşim ayarı hiç yoktur.

Yine de bir boşluğu kapattık: alma titreşimini tetikleyen satırın testi yoktu, bu yüzden gelecekteki bir düzenleme bağlantıyı sessizce koparabilirdi. Artık var. İki soru açık bırakılmak yerine netleştirildi. Ses sessiz anahtarını izlemeye devam ediyor — ayarlar ekranı bunu zaten yazıyor — ve titreşim anahtarı, eklenirse o metinle birlikte ele alınmak üzere yayın öncesi listeye kondu.

## Sık sorulan sorular

### Telefon sessizdeyken neden ses yok?

Efektler sessiz anahtarını izleyen ambient ses kategorisini kullanır.

### Titreşim için bir ayar var mı?

Hayır. Alma sırasında tek bir orta düzey dokunuştur, her zaman açıktır, kendi ayarı yoktur.
