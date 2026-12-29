---
title: On bir panel, tek bir yaprak
description: Inkisle'da oyunun üzerine çizilen on bir ayrı panel vardı. Hepsini ekranın yüzde 60'ını geçmeyen tek bir yaprakla değiştirdik.
slug: eleven-overlays-one-sheet
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, paneller, mobil yerleşim, arayüz
image_alt: Bir telefon ekranının yarısını biraz aşacak kadar yükselen kâğıt yaprak, arkadaki ada tahtasını geriye itiyor.
copy_review: iris 2026-12-24
published: 2026-12-29T14:53+09:00
---

Geliştirme boyunca Inkisle'da oyunun üzerine açılan on bir ayrı panel birikti: ayarlar, dil seçici, sürüm notları, mağaza, destekçi kartı, liman, bölüm kartı, deniz girişi, takma ad, atlama teklifi ve sonuç yaprağı. Her biri kendi başına yapıldığı için yükseklikleri, köşeleri ve kapatma düğmeleri zamanla ayrıştı. Hepsini tek bir ortak yaprağa yazdık ve ona tek bir kural verdik: ekranın yüzde 60'ından fazlasını asla kaplamaz. Inkisle'ı iOS için geliştiriyoruz.

Ortak yaprak üstte küçük bir tutamaç, bir köşede kapatma düğmesi ve kendi iç kaydırmasını tutar, altına artık “kapat” düğmesi koymaz. Bir panelin gerçekten ihtiyaç duyduğu ana düğme — Denize açıl, Başla, takma adı doğrula — kaydırmanın altındaki sabit altlıkta durur, böylece gövde uzun olsa da hep erişilebilir kalır.

İki ekran bilerek yalnızca kapatma düğmesi kuralının dışında kalır. Final tam ekran bir sayfadır, panel değildir. Sonuç yaprağı yaprak olarak kalır ve yüzde 60 sınırına uymayı sürdürür, ama yeniden ya da sonraki arasında seçim yapmaya zorladığı için kapatma düğmesi tutmaz.

## Sık sorulan sorular

### Bir panel ne kadar yükselir?

Ekran yüksekliğinin yüzde 60'ından fazla değil; gövde içinde kayar.

### Bir panelin ana düğmesi nerede?

Kaydırmanın altındaki sabit altlıkta, yani her zaman erişilebilir.
