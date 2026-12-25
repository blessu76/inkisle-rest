---
title: Denizin adının önünde duran bir yol
description: Inkisle'ın deniz haritasında, bir denizden çıkan yol o denizin başlığının tam içinden düz yukarı gidiyordu. Yol çizgisini adın arkasına kibarca çektik ve onu koruyan bir piksel testi ekledik.
slug: a-road-that-stops-at-the-names
lang: tr
translation_of: en
category: making-of
keywords: Inkisle, deniz haritası, rota, çizim sırası, karşıtlık
image_alt: Bir adadan deniz başlığına doğru yükselen, tam harflerin önünde duran noktalı bir rota çizgisi.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

Inkisle'ın deniz haritası, denizlere göre gruplanmış aşamalardan oluşan uzun bir yoldur. Her denizin tepesinde bir başlık vardır. Bir rota çizgisi bir denizin en üst adasından çıkıp düz yukarı gider ve dar bir telefonda bu çizgi doğrudan denizin adının içinden geçiyordu. Ad hâlâ okunabiliyordu — harfler üstte çiziliyordu — ama harflerin arasındaki boşluklardan görünen noktalı çizgi bir hata gibi görünüyordu ve öyleydi. Inkisle iOS için geliştirilmektedir.

## Aslında yanlış olan neydi

Başlık katman sırasında zaten rotanın üstünde çiziliyordu, yani yolun metni kaplaması söz konusu değildi. Sorun, başlığın bir zemini olmamasıydı: deniz başlıklarının çoğu küçük bir kâğıt plaka üzerinde durur, ama sade olanlar durmaz, bu yüzden yol her harfin çevresindeki boşluktan görünüyordu. Bir denizden çıkan rota, o denizin en yüksek adasından yükselip başlığı keser; bu, telefon genişliğinde 22, 2-3, 5-4 ve 14-4 gibi belirli denizlerde olur.

## Düzeltme

Başlığın yerini, başlığın kullandığı aynı yazı tipi, ölçek ve yan boşluklarla, biraz iç boşluk bırakarak ölçüyoruz ve sonra o yerin içindeki rotayı siliyoruz. Adalar dokunulmaz; yalnızca rota kendi katmanına çizilir ve ölçülen her yer o katmandan yumuşak, bulanık bir kenarla oyulur, böylece çizgi sert bir çizgiyle kesilmek yerine harflerin hemen önünde sönümlenir. Bir hikâye kartı açıkken başlık gizlenir, o zaman oymaya gerek kalmaz. Başlıkta başka hiçbir şey — renkleri, kâğıt denizlerdeki plakası, yeri — değişmedi.

## Test

Artık bir test bunu doğrudan denetliyor. Bir dizi deniz ve iki genişlik için, "temizlenmiş" başlığın oyulan yerin içinde kaldığını doğrular ve rotanın başlığın altından geçtiği denizlerde aynı pikselleri yol varken ve yokken iki kez çizip harflerin altında sıfır farklı piksel ister. Düzeltmeden önce bu sayı sıfır değildi; sonra sıfırdır. Değişiklik güncel ana hat üzerinde yapıldı, yani düzeltme en yeni kodun üzerinde duruyor.

## Doğrulamadığımız şeyler

Düzeltme yalnızca test görüntüleriyle denetlendi; orada yazı tipi bir kutu, ve yalnızca iki genişlik ile iki dilde. Geniş bir ekranda (yatay iPad) rota bunun yerine başlığın yanından geçer; o yerleşimin kendi testini hâlâ geçtiğini doğruladık ama yeniden görüntülemedik. Çok dar bir genişlikte (320), iki satıra sarkan bir İngilizce başlık yine de en üstteki adanın kenarına değebilir; o yerleşim bu değişiklikten öncesine aittir ve burada kapsam dışıdır. Gerçek bir telefonda bakmadık.

## SSS

### Inkisle'ın haritasında neden denizin adını kesen noktalı bir çizgi vardı?

Bir denizden çıkan rota, en üstteki adasından yükselip başlığı kesiyordu ve sade başlıkların onu gizleyecek bir zemini yoktu. Artık çizgi, başlığın bulunduğu yerde siliniyor.

### Adalar yer değiştirdi mi?

Hayır. Yalnızca rota çizgisinin çizimi değişti; adaların konumları, renkler ve başlığın kendisi aynı.
