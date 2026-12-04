---
title: Saat papan mencapai tepi kiri
description: Papan pertempuran Inkisle membentang hingga tepi layar. Kami menguji apa yang terjadi saat jari mulai menyeret dari tepi itu.
slug: when-the-board-meets-the-left-edge
lang: id
translation_of: en
category: making-of
keywords: Inkisle, papan pertempuran, gestur tepi, kendali sentuh
image_alt: Panah berwarna koral berawal dari tepi kiri bingkai ponsel dan mengarah ke kotak seleksi bergaris putus-putus di laut.
copy_review: iris 2026-11-30
published: 2026-12-04T17:35+09:00
---

Saat kamu mulai menyeret dari tepi kiri dalam pertempuran Inkisle, papan perlu menerima gerakan itu. Dalam tata letak ponsel yang kami uji, tepi tersebut termasuk area bermain. Jika dimulai di laut lepas, gerakan seret dapat membuat kotak untuk memilih pulau. Kami sedang mengembangkan Inkisle untuk iOS.

Dalam pengujian antarmuka, kami masuk ke pertempuran dari peta laut dengan layar tegak selebar 375 dan 320 piksel logis. Kami mulai menyeret dari bagian atas, tengah, dan bawah tepi kiri papan. Papan menerima gerakan itu dan pertempuran tetap terbuka setelah jari dilepas. Pada pengujian terpisah dengan lebar 375 piksel logis, gerakan seret dari laut lepas menghasilkan kotak seleksi.

Kami juga memastikan pertempuran tertutup saat pengujian mengirim permintaan kembali ke aplikasi. Gestur diperiksa dengan sentuhan simulasi. Respons tepi layar masih perlu diperiksa langsung pada iPhone.

## FAQ

### Apa yang terjadi jika gerakan seret dimulai di laut lepas pada tepi kiri?

Dalam pengujian dengan lebar 375 piksel logis, papan menggambar kotak seleksi dan pertempuran tetap terbuka.

### Berapa lebar layar yang diuji?

Kami menggunakan tata letak tegak dengan lebar 375 dan 320 piksel logis.
