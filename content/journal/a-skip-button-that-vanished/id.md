---
title: Tombol lewati yang menghilang
description: Di langit siang yang terang pada intro, tombol lewati Inkisle menjadi gelap dan hilang di balik garis kecepatan. Kami memberinya warna tetap terang di atas gelap dan uji pada lima waktu dalam sehari.
slug: a-skip-button-that-vanished
lang: id
translation_of: en
category: making-of
keywords: Inkisle, intro, tombol lewati, kontras, antarmuka
image_alt: Rangka ponsel dengan langit siang terang, garis kecepatan melintasinya, dan tombol kecil yang tajam di sudut bawah yang tetap terbaca di atasnya.
copy_review: iris 2026-12-24
published: 2026-12-30T15:41+09:00
---

Intro Inkisle menampilkan langit singkat saat dibuka, dan tombol lewati muncul di salah satu sudut tak lama kemudian. Tombol itu mengambil teks dan latarnya dari palet langit yang sama yang dipakai intro — warna judul palet untuk label, dan warna yang sama dengan opasitas rendah untuk latar. Kami mengembangkan Inkisle untuk iOS.

Itu berhasil di sebagian besar langit. Namun pada palet siang yang terang, warna judulnya gelap, sehingga tombol menjadi teks gelap di atas lempeng yang hampir transparan. Garis kecepatan intro melintas tepat di sebelahnya, dan labelnya tenggelam ke dalamnya. Tombolnya masih ada dan masih bisa disentuh; ia hanya berhenti terlihat.

Perbaikannya menghentikan tombol mengikuti palet sama sekali. Labelnya kini putih tetap 15 poin dan tebal dengan bayangan, lempengnya hitam 70 persen, dan ia menyimpan tepi putih tipis. Area sentuhnya minimal 88 kali 48 piksel logis, ia berada paling atas dalam tumpukan, dan tetap di dalam area aman di sudut bawah dengan sedikit jarak. Semua itu tidak berubah menurut waktu.

Sebuah uji widget kini memeriksa tombol pada lima waktu dalam sehari — fajar, pagi, siang, senja, dan malam. Untuk masing-masing, uji itu memastikan labelnya terang di atas gelap, tepi dan ukurannya benar, tombolnya berada di lapisan teratas dan tetap di layar. Kami menambahkan uji itu bersama perbaikannya.

## Pertanyaan umum

### Mengapa tombol lewati di intro menghilang?

Tombol itu memakai warna judul palet langit, yang gelap di langit siang terang, sehingga labelnya tenggelam ke latar dan garis kecepatan di belakangnya.

### Apakah perbaikannya bergantung pada waktu?

Tidak. Tombolnya kini memakai warna tetap terang di atas gelap, jadi tampak sama di setiap waktu.
