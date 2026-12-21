---
title: Mengapa halaman toko menulis «16 tahun ke atas»
description: Kami menetapkan pemberitahuan usia Inkisle pada 16 tahun ke atas dan mencatat, berdasar kode, apa yang dikumpulkan aplikasi dan apa yang tidak. Tidak ada server pengembang, tidak ada analitik, tidak ada SDK iklan; satu-satunya kolom teks bebas adalah nama panggilan.
slug: why-the-store-page-says-sixteen-plus
lang: id
translation_of: en
category: making-of
keywords: Inkisle, batas usia, privasi, pengumpulan data
image_alt: Selembar kertas dengan tanda 16+ besar dan di sampingnya tiga nampan kecil kosong berlabel akun, analitik, dan iklan.
copy_review: quill 2026-12-11
---

Inkisle adalah game tenang tentang pulau dan tinta, tetapi ketenangan tidak menentukan pemberitahuan usia. Halaman toko harus menjawab untuk siapa game ini, dan jawaban itu harus tahan sekaligus terhadap aturan privasi anak di beberapa negara. Kami menetapkan pemberitahuan pada 16 tahun ke atas dan membersihkan apa pun yang mengarah ke sebaliknya. Kami sedang mengembangkan Inkisle untuk iOS. Belum ada halaman toko yang tayang.

Di sisi kode, sedikit yang harus dihapus. Dua belas bahasa aplikasi tidak pernah memakai kata anak, bocah, atau keluarga, jadi tidak ada layar yang perlu ditulis ulang — kami hanya menambahkan satu baris yang menyebut usia, di setiap bahasa. Teks toko justru sebaliknya: ada satu baris yang condong ke kategori anak, dan kami mengubahnya agar dengan jelas menyatakan bahwa game ini bukan untuk anak dan tidak memilih kategori anak.

## Apa yang dikumpulkan aplikasi dan apa yang tidak

Kami mencatat jawabannya berdasar kode, bukan ingatan, karena formulir toko memintanya sebagai ya atau tidak. Tidak ada data yang sampai ke server yang kami jalankan. Di aplikasi tidak ada akun, tidak ada masuk, tidak ada SDK analitik, tidak ada SDK iklan, dan tidak ada SDK crash. Pengenal yang dicari pelacak — ID iklan dan berbagai ID perangkat — bahkan tidak dibaca.

Yang ada memang kecil. Nama panggilan yang kamu isi untuk papan skor adalah teks bebas dua sampai dua belas karakter, disimpan di perangkat dan, bila iCloud aktif, di penyimpanan iCloud pribadimu sendiri, bukan di kami. Di iOS papan skor hanya mengirim skor ke Game Center; nama panggilan tidak pernah ikut. Pembayaran, bila nanti ada, ditangani oleh toko itu sendiri.

## Label yang menyusul

Apple dan Google sama-sama menanyakan formulir «data apa yang kamu kumpulkan», dan jawaban jujur kami adalah: hampir tidak ada. Menuliskannya justru intinya — daftar pendek yang bisa kami pertahankan lebih baik daripada paragraf yang tidak. Dua tempat mungkin masih perlu langkah usia nanti: nama panggilan teks bebas dan komentar, bila situs web kelak menyalakannya. Kami mencatatnya dan tidak membangunnya. Kami juga mencatat satu pertanyaan terbuka: bagaimana sinkronisasi iCloud nama panggilan dan skor Game Center harus dijawab di label privasi belum sepenuhnya selesai, dan itu harus dicocokkan dengan konsol toko sebelum apa pun dikirim.

## FAQ

### Apakah Inkisle mengumpulkan data saya?

Tidak ada data yang masuk ke server yang kami jalankan. Tidak ada akun, analitik, atau SDK iklan; nama panggilan tetap di perangkatmu atau iCloud-mu sendiri.

### Mengapa 16 tahun ke atas?

Kami menetapkan satu batas usia untuk seluruh studio dan menuliskannya di aplikasi dan teks toko, sehingga tidak ada layar yang menyiratkan game ini untuk anak.
