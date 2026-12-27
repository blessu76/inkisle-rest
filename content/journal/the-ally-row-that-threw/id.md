---
title: Baris sekutu yang melempar galat di laut terakhir
description: Babak 30 Inkisle menambahkan persekutuan. Ketika babak-babak baru masuk ke jalur utama, sebuah baris kecil yang mendaftar sekutumu mencari tim pemain dengan cara keliru dan melempar galat di bingkai pertama. Inilah perbaikan satu baris dan mengapa ia lolos dari gerbang uji yang hijau.
slug: the-ally-row-that-threw
lang: id
translation_of: en
category: making-of
keywords: Inkisle, persekutuan, bug, mesin, pengujian
image_alt: Dua bentuk pulau bersahabat yang dihubungkan garis pendek, dengan tanda petunjuk kecil di atasnya.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

Babak 30 adalah babak ketika Inkisle memperkenalkan persekutuan: ketika dua pihak bersahabat, pulau-pulau mereka dihitung sebagai satu pihak, dan sebuah level bisa dimenangkan dengan mempertahankan separuh papan. Membawa babak-babak baru ke jalur utama berarti menyambungkan persekutuan ke bagian-bagian gim yang sudah ada, dan salah satu bagian itu rusak. Inkisle sedang dikembangkan untuk iOS.

## Apa yang rusak

Layar pertempuran menyimpan baris kecil yang menunjukkan pihak mana yang bersahabat. Untuk mengisi baris sebuah kursi, ia mencari tim kursi itu. Kursi dinomori dari satu, dan kursi satu adalah pemain. Pencarian untuk setiap kursi lain menelusuri daftar pemain komputer, tetapi kursi satu tak punya pemain komputer di belakangnya, jadi bertanya dengan cara biasa untuk tim kursi satu tak menemukan apa pun dan melempar galat pada bingkai pertama sebuah papan digambar. Level-level babak itu dibangun di cabangnya sendiri, tempat ia diperiksa, tetapi penyambungan dengan layar bersama menyingkap celahnya.

## Perbaikannya

Satu baris. Sebelum menelusuri para pemain komputer, kode kini memeriksa apakah kursi itu milik pemain: jika ya, ia mengembalikan tim pemain langsung, dan hanya jika bukan barulah ia menelusuri pemain komputer. Peta dan aturan dua pemain tak tersentuh, dan babak-babak lama tetap berperilaku sama.

## Mengapa gerbang hijau tak menangkapnya

Ini bagian yang jujur. Tim punya gerbang uji hijau yang lulus di cabang babak itu sendiri dan lagi di jalur gabungan, namun galatnya tetap sampai ke layar bersama. Uji gerbang untuk babak-babak baru menjalankan mesin gim secara langsung, lewat aturan dan bot, tetapi tidak lewat penggambaran layar tempat baris itu berada, jadi baris yang melempar galat itu tak pernah dijalankan oleh uji. Kami juga tidak menambahkan uji layar untuknya dalam perubahan ini; perbaikannya datang dari membaca kode selama penggabungan. Itu batas nyata dari apa yang dijaga gerbang: ia menutup aturan dan keseimbangan dengan baik, dan layar lebih sedikit.

## Yang belum kami periksa

Perbaikannya diverifikasi oleh jalur gabungan yang berhasil dibangun dan uji aturannya yang lulus, bukan dengan membuka babak 30 di ponsel. Kami juga tidak menambahkan uji yang akan menangkap galat aslinya, jadi kelas kesalahan yang sama bisa lolos lagi di jalur layar. Kami mencatatnya di sini alih-alih mengklaim gerbang kini menutupinya.

## Pertanyaan umum

### Apa yang menyebabkan galat di babak 30 Inkisle?

Sebuah baris di layar pertempuran mencari tim pemain dengan cara yang sama seperti mencari tim pemain komputer, dan pemain tak punya pemain komputer di belakangnya, jadi ia melempar galat di bingkai pertama.

### Apakah tertangkap oleh uji?

Tidak. Aturan babaknya diuji, tetapi baris layar tempat galat itu berada tak dijalankan oleh uji, jadi gerbang hijau tetap meloloskannya ke jalur gabungan.
