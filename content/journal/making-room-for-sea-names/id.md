---
title: Memberi ruang untuk nama laut
description: Pada peta yang sempit, titik-titik rute terlihat di sela beberapa nama laut. Kini rute menyisakan celah yang mengikuti ukuran judul.
slug: making-room-for-sea-names
lang: id
translation_of: en
category: making-of
keywords: Inkisle, peta laut, desain peta, nama laut, perenderan
image_alt: Dua penanda pulau dihubungkan oleh rute bertitik yang terputus di sekitar garis-garis yang menggambarkan judul laut.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

Pada peta laut Inkisle, sebuah rute menghubungkan level-level permainan. Di tampilan yang lebih sempit, jalur keluar dari satu laut kadang melintas tepat di belakang namanya. Teks sudah digambar di atas rute, tetapi titik-titiknya masih terlihat di sela huruf.

Kami sedang mengembangkan Inkisle untuk iOS.

## Celah yang mengikuti ukuran judul

Peta mengukur judul dengan gaya, skala teks, dan lebar yang sama seperti saat menggambarnya. Area itu dikosongkan pada lapisan rute dengan tepian yang halus. Pulau dan air tetap terlihat di bagian tersebut, dan rute berlanjut di sisi lain judul.

## Mencari piksel yang masih terlihat

Dalam pengujian widget, kami menggambar bagian peta yang sama dengan garis utuh, lalu dengan garis bertitik. Kami membandingkan piksel di bawah judul pada bagian yang akan dilalui rute. Pengujian mencakup bahasa Korea dan Inggris pada lebar 320, 375, dan 440 piksel. Yang diperiksa adalah gambar pada tata letak pengujian. Membaca peta di ponsel yang dipegang langsung perlu diperiksa tersendiri.

## Pertanyaan umum (FAQ)

### Apa yang berubah di peta laut?

Rute menyisakan celah di sekitar judul laut. Pulau dan air tetap terlihat di sana.

### Berapa lebar layar yang diperiksa dalam pengujian widget?

Lebar 320, 375, dan 440 piksel diperiksa dalam bahasa Korea dan Inggris.
