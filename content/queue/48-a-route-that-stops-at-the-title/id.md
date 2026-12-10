---
title: Rute yang berhenti di judul
description: Di peta laut, garis rute melewati judul laut. Kami memotongnya agar garis terputus tepat sebelum kata-katanya.
slug: a-route-that-stops-at-the-title
lang: id
translation_of: en
category: making-of
keywords: Inkisle, peta laut, gambar, antarmuka
image_alt: Garis rute putus-putus yang naik dari sebuah pulau dan berhenti tepat sebelum judul, lalu muncul lagi di atasnya.
copy_review: quill 2026-12-08
---

Di peta Inkisle, setiap laut punya judul di atas, dan garis rute putus-putus menuju keluar laut ke laut berikutnya. Di sebagian laut, rute naik lurus menembus judul, sehingga titik-titiknya melintasi kata-kata. Kami menggambar judul di atas garis, tetapi judul tak punya latar, jadi garisnya tetap terlihat di antara huruf. Kami mengembangkan Inkisle untuk iOS.

Perbaikannya mengukur judul dengan gaya teks, skala, dan lebar yang sama seperti yang dipakai peta, lalu menggambar rute ke lapisan terpisah dan memotong persis bentuk itu dengan tepi lembut. Pulau-pulaunya tak tersentuh, dan rute kini terputus tepat sebelum judul lalu berlanjut di atasnya. Saat kartu cerita sebuah laut terbuka dan judulnya tersembunyi, potongan itu juga tak digambar.

Sebuah uji menggambar setiap laut pada lebar ponsel 320, 375, dan 440 piksel logis dalam bahasa Korea dan Inggris. Di tempat rute lewat di bawah judul, uji itu menggambar titik yang sama dua kali — sekali dengan rute disembunyikan dan sekali ditampilkan — dan piksel di bawah judul harus cocok. Uji itu gagal pada kode lama dan kini lulus, dan delapan uji peta terkait tetap lulus.

## Pertanyaan umum

### Kenapa rutenya melintasi judul?

Judul digambar di atas garis tetapi tak punya latar, jadi titik-titiknya terlihat di antara huruf.

### Bagaimana ini diperbaiki sekarang?

Rute digambar di lapisannya sendiri dan bentuk judul dipotong dari situ dengan tepi lembut.
