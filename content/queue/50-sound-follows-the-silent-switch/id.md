---
title: Suara yang mengikuti tombol senyap
description: Permintaan internal mendorong kami memeriksa apakah pengaturan suara dan getaran Inkisle benar-benar bekerja. Kami menelusuri jalurnya dari ujung ke ujung dan tak menemukan cacat. Di iPhone suara mengikuti tombol senyap dengan sengaja, dan getaran tak punya pengaturan sendiri.
slug: sound-follows-the-silent-switch
lang: id
translation_of: en
category: making-of
keywords: Inkisle, suara, getaran, tombol senyap
image_alt: Ponsel dengan tombol senyap aktif, gambar pengeras suara kecil yang dicoret di sebelahnya, dan tanda getaran lembut.
copy_review: quill 2026-12-11
---

Permintaan internal meminta kami memeriksa apakah pengaturan suara dan getaran Inkisle benar-benar sampai ke pengeras suara dan motor — dengan catatan bahwa, meski pengaturan dinyalakan, di sebagian permainan tetap tampak tak ada apa-apa. Sebelum mengubah apa pun, kami menelusuri seluruh jalur di Inkisle — dari tombol di pengaturan, melewati nilai yang tersimpan, sampai tempat suara diputar dan tempat getaran menyala — dan jalurnya utuh dari ujung ke ujung. Kami tak menemukan cacat untuk diperbaiki di kode. Kami mengembangkan Inkisle untuk iOS.

Di iPhone suara memakai kategori audio ambient, yang dengan sengaja mengikuti tombol senyap: saat ponsel disenyapkan, efeknya tetap sunyi. Itu jawaban paling mungkin untuk “saya menyalakan suara dan tak mendengar apa pun”, dan itu pilihan produk, bukan cacat. Getaran adalah satu ketukan sedang saat sebuah pulau diambil, selalu menyala, tanpa pengaturan sendiri — jadi tak ada pengaturan getaran di Inkisle yang bisa gagal.

Satu celah tetap kami tutup: baris yang menyulut getaran pengambilan tak punya uji, jadi suntingan di masa depan bisa memutus sambungannya diam-diam. Sekarang ada. Dua pertanyaan justru sudah diputuskan, bukan dibiarkan terbuka. Suara tetap mengikuti tombol senyap — itulah sebabnya layar pengaturan sudah mengatakannya — dan tombol getaran diletakkan di daftar pra-rilis, untuk ditambahkan bersama teks itu jika nanti dibuat.

## Pertanyaan umum

### Kenapa tak ada suara saat ponsel disenyapkan?

Efeknya memakai kategori audio ambient, yang dengan sengaja mengikuti tombol senyap.

### Adakah pengaturan untuk getaran?

Tidak. Itu satu ketukan sedang saat pengambilan, selalu menyala, tanpa pengaturan sendiri.
