---
title: Pindah ke Flutter baru lewat satu gerbang
description: Inkisle berjalan di atas kit aplikasi bersama. Saat rantai alat beralih ke Flutter 3.50.1, kami tidak sekadar menaikkan lalu berharap. Kami menetapkan satu kriteria penerimaan dan membiarkan kenaikan kit ikut di dalamnya.
slug: moving-to-flutter-3-50-in-one-gate
lang: id
translation_of: en
category: making-of
keywords: Inkisle, Flutter, kit aplikasi, peningkatan, pengujian
image_alt: Dua lembar kertas bertumpuk, yang bawah bertanda nama versi lama, dan satu garis gerbang tebal melintang di keduanya.
copy_review: quill 2026-12-11
---

Inkisle bukan satu basis kode yang berdiri sendiri. Game ini duduk di atas kit aplikasi bersama yang dipakai beberapa aplikasi, dan kit itu duduk di atas Flutter. Saat rantai alat bergerak, semua di atasnya ikut bergerak, dan bagian yang berisiko bukanlah nomor versi — melainkan apa yang diam-diam berubah di bawahnya. Kami sedang mengembangkan Inkisle untuk iOS dan Android.

Karena itu kami mengikat kedua perpindahan menjadi satu, bukan satu per satu. Penaikan ke Flutter 3.50.1 dan perubahan kit ditahan pada satu set kriteria penerimaan: gerbang hijau lolos, lembar nama panggilan benar di terang dan gelap, satu build menimpa simpanan build lama tanpa kehilangan kemajuan, dan bundel rilis Android lolos pemeriksaan berkas titik. Satu daftar, diperiksa sekali, sebelum salah satu perpindahan dihitung selesai.

Kami mulai dari dua keadaan yang sudah diketahui, bukan dugaan. Satu cabang adalah pasangan lama — build 24 di kit 0.5.0. Cabang lain adalah build yang telah melewati satu putaran TestFlight di kit lebih baru, yang membawa iCloud dan Game Center. Memilih di antara keduanya adalah keputusan sebenarnya; nomor versi hanya menggambarkannya.

## Apa yang sebenarnya ditangkap gerbang

Pada putaran pertama kami memvalidasi kandidat dengan menjalankan analisis Dart dan membangun untuk simulator iPhone 375pt, tempat kami menyimpan nama panggilan dan rekor satu lawan satu lalu membacanya kembali. Itulah jenis pemeriksaan yang sering rusak diam-diam saat versi naik — bukan kompilasi, melainkan hal-hal kecil yang diingat. Gunanya satu gerbang adalah kegagalan ditemukan di satu tempat, pada satu saat, bukan muncul berhari-hari kemudian sebagai simpanan yang tidak bisa dimuat.

Kami menulis ini selagi pemeriksaan masih berjalan, jadi kami berkata terus terang: kriteria sudah ditetapkan, putaran awal hijau, dan dua yang terakhir — kasus menimpa simpanan dan pemeriksaan bundel Android — masih harus dipastikan sebelum kami menyebutnya selesai. Kami lebih suka menerbitkan gerbang apa adanya daripada mengumumkan versi yang belum selesai kami buktikan.

## FAQ

### Mengapa Flutter dan kit dinaikkan bersama?

Karena risikonya ada pada apa yang berubah di bawahnya, bukan pada nomor versi. Satu gerbang penerimaan menutup kedua perpindahan sekaligus.

### Apa yang diperiksa gerbang?

Gerbang hijau, lembar nama panggilan di terang dan gelap, apakah simpanan lama bertahan pada build baru, dan pemeriksaan berkas titik pada bundel Android.
