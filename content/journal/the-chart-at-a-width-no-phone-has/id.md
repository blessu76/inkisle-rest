---
title: Peta pada lebar yang tak dimiliki ponsel mana pun
description: Inkisle tidak punya versi web maupun mode lanskap, jadi untuk memeriksa bagaimana petanya berperilaku di layar sangat lebar kami menggambarnya di dalam pengujian pada 1280 piksel lalu membaca angkanya. Kode tidak berubah; satu pengujian ditambahkan.
slug: the-chart-at-a-width-no-phone-has
lang: id
translation_of: en
category: making-of
keywords: Inkisle, peta laut, tata letak, pengujian, layar lebar
image_alt: Peta lebar dengan satu baris bentuk pulau yang membentang, dan garis tepi putus-putus di kedua sisinya.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

Peta laut Inkisle dibuat untuk ponsel yang dipegang tegak dengan satu tangan, dan hanya dalam bentuk itulah aplikasi ini dirilis: tidak ada versi web, tidak ada mode lanskap. Jadi ketika muncul pertanyaan tentang bagaimana peta itu tampak di layar sangat lebar, alat yang biasa tidak bisa dipakai — tidak ada jendela untuk membukanya. Kami menjawabnya dengan menggambar peta di dalam pengujian pada lebar 1280 piksel lalu membaca angkanya. Inkisle sedang dikembangkan untuk iOS.

## Mengapa lewat pengujian

Pengujian bisa menata layar pada ukuran apa pun, bahkan ukuran yang tidak dimiliki perangkat yang didukung. Kami menempatkan peta pada 1280 kali 900 piksel logis, memuat simpanan dengan keempat belas laut selesai, dan memakai huruf bulat tebal untuk labelnya. Lebar itu lebih lebar daripada ponsel mana pun dan daripada tablet yang dipegang dengan cara biasa, jadi ia menguji tata letak lebih keras daripada perangkat sungguhan. Pengujian yang sama juga menjalankan peta pada 768 piksel, sehingga keduanya diperiksa berdampingan.

## Yang kami lihat

Dua hal, keduanya soal kasus lebar.

- **Simpulnya tetap di dalam.** Peta menata tahapnya dalam baris dengan jarak vertikal tetap, jadi membentangkannya ke samping tidak membuatnya bertumpuk atau terpotong. Pemeriksaan angka memastikan titik tengah tiap simpul, ditambah area sentuhnya, tetap di dalam tepi kiri dan kanan baik pada 1280 maupun 768.
- **Simpulnya membentang, bukan bertabrakan.** Karena jarak antarbaris tidak berubah, layar lebar hanya memberi tata letak yang sama lebih banyak ruang di sisi. Tidak ada yang bertumpuk atau terpotong pada tangkapan layar lebar itu.

## Yang kami tambahkan

Satu berkas pengujian kecil dengan tiga pemeriksaan — dua pemeriksaan batas angka di atas dan satu penggambaran seluruh peta pada 1280, yang memastikan setiap simpul digambar dengan warna bukan putih dan tidak ada yang melempar kesalahan. Tidak ada perbandingan mata dengan gambar tersimpan, karena satu set angka sudah cukup untuk tata letak tanpa gambar tetap. Tidak ada kode permainan yang berubah karena ini, jadi perubahannya hanya sebuah pengujian.

## Yang belum kami pastikan

Huruf pada pengujian berupa balok, jadi label Korea dan non-Latin lain tampak sebagai bentuk terisi di tangkapan layar; angka dan huruf Latin memakai huruf sungguhan. Penggambaran itu pengujian, bukan jendela sungguhan, dan kami belum membuka peta di tablet atau ponsel sungguhan pada lebar ini. Dan pemeriksaan ini tidak masuk ke gerbang harian — di lingkungan pengujian, kasus terberat hanya berjalan saat diminta, jadi kemunduran pada tata letak sangat lebar masih bisa lolos kalau tidak ada yang menjalankannya.

## Pertanyaan umum

### Apakah peta Inkisle berfungsi di layar lebar?

Dalam pengujian, tata letaknya membentang ke samping dan tetap di dalam tepi pada layar sangat lebar, tetapi Inkisle dirilis untuk ponsel yang dipegang tegak, tanpa mode lanskap dan tanpa versi web.

### Apakah ini mengubah kode permainan?

Tidak. Ini menambahkan pengujian yang menggambar peta pada 1280 dan 768 piksel; permainannya sendiri tidak disentuh.
