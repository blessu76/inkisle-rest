---
title: Jalan yang berhenti di depan nama laut
description: Di peta laut Inkisle, jalan yang keluar dari sebuah laut menanjak lurus menembus judul laut itu sendiri. Kami membuat garis rutenya menyingkir dengan sopan ke belakang nama, dan menambahkan uji piksel yang menjaganya.
slug: a-road-that-stops-at-the-names
lang: id
translation_of: en
category: making-of
keywords: Inkisle, peta laut, rute, urutan gambar, kontras
image_alt: Garis rute bertitik yang menanjak dari sebuah pulau menuju judul laut dan berhenti tepat sebelum hurufnya.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

Peta laut Inkisle adalah jalan panjang berisi level yang dikelompokkan menjadi laut-laut. Tiap laut punya judul di atasnya. Sebuah garis rute berangkat dari pulau paling atas di suatu laut dan menanjak lurus, dan di ponsel sempit garis itu melewati nama laut begitu saja. Namanya masih terbaca — hurufnya digambar di atas — tetapi garis bertitik yang mengintip di celah antar huruf tampak seperti kesalahan, dan memang begitu. Inkisle sedang dikembangkan untuk iOS.

## Apa yang sebenarnya salah

Judulnya sudah digambar di atas rute dalam urutan lapisan, jadi ini bukan kasus jalan yang menutupi teks. Masalahnya adalah judulnya tak punya alas: sebagian besar kepala laut duduk di atas pelat kertas kecil, tetapi yang polos tidak, jadi jalan itu mengintip di ruang sekitar tiap huruf. Rute yang keluar dari sebuah laut naik dari pulau tertinggi laut itu dan melintasi kepala, yang terjadi pada lebar ponsel di laut tertentu seperti 22, 2-3, 5-4, dan 14-4.

## Perbaikannya

Kami mengukur tempat judul dengan huruf, skala, dan margin samping yang sama seperti kepala, menyisakan sedikit jarak, lalu menghapus rute di dalam tempat itu. Pulau-pulaunya tak tersentuh; hanya rutenya digambar ke lapisan sendiri, dan setiap tempat yang diukur dilubangi dari lapisan itu dengan tepi lembut dan kabur, sehingga garisnya memudar tepat sebelum hurufnya alih-alih dipotong keras. Saat kartu cerita terbuka, kepalanya tersembunyi, jadi tak perlu lubang saat itu. Tidak ada hal lain pada kepala — warnanya, pelatnya di laut kertas, tempatnya — yang berubah.

## Ujinya

Sebuah uji kini memeriksa ini secara langsung. Untuk sejumlah laut dan dua lebar, uji ini memastikan judul "selesai" berada di dalam tempat yang dilubangi, dan pada laut tempat rute lewat di bawah judul, uji ini menggambar piksel yang sama dua kali, dengan dan tanpa jalan, dan menuntut nol piksel berbeda di bawah hurufnya. Sebelum perbaikan, angka itu bukan nol; sesudahnya, nol. Perubahan ini dibuat di atas jalur utama terkini, jadi perbaikannya duduk di atas kode terbaru.

## Yang belum kami periksa

Perbaikannya diperiksa dengan render uji, yang hurufnya kotak, pada dua lebar dan dua bahasa. Di layar lebar (iPad mendatar) rutenya lewat di samping judul; kami memastikan tata letak itu masih lulus ujinya sendiri, tetapi tidak memotretnya ulang. Pada lebar sangat sempit (320), judul bahasa Inggris yang terlipat dua baris masih bisa menyentuh tepi pulau teratas; tata letak itu sudah ada sebelum perubahan ini dan di luar cakupan di sini. Kami belum melihatnya di ponsel sungguhan.

## Pertanyaan umum

### Mengapa ada garis bertitik melintasi nama laut di peta Inkisle?

Rute yang keluar dari sebuah laut naik dari pulau teratasnya dan melintasi kepala, dan kepala yang polos tak punya alas untuk menyembunyikannya. Kini garisnya dihapus di tempat judulnya berada.

### Apakah pulau-pulaunya bergeser?

Tidak. Hanya gambar garis rutenya yang berubah; posisi pulau, warnanya, dan kepalanya sendiri sama.
