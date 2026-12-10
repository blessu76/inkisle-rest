---
title: Belum ada awan di Android
description: Di iOS, Inkisle menyimpan kemajuan di iCloud. Di Android, kode yang sama mundur ke perangkat saja, dan papan peringkat tetap tersembunyi sampai kit bersama punya jalur Android.
slug: no-cloud-on-android-yet
lang: id
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, papan peringkat
image_alt: Dua garis luar ponsel, satu tersambung ke awan dan satu berdiri sendiri, di samping bingkai papan skor kosong.
copy_review: quill 2026-12-11
---

Inkisle menyimpan kemajuan lewat satu bagian kode bersama. Di iOS, kode itu menyerahkan ke game penyimpanan yang ditopang iCloud, sehingga kemajuan, pilihan bahasa dan nama panggilan, serta saldo Ink gratis mengikuti akun Apple yang sama ke perangkat lain. Di Android, panggilan yang sama mengembalikan penyimpanan yang menahan semuanya di ponsel. Kami mengembangkan Inkisle untuk iOS dan Android.

Papan peringkat mengikuti pola yang sama. iOS mengirim skor lewat Game Center. Di Android, kode meminta penerima skor dan menerima satu yang tak melakukan apa pun, dan id aplikasi Play Games serta id papan masih kosong, jadi layar papan peringkat tetap tersembunyi alih-alih menampilkan tombol yang tak bisa bekerja.

Ini titik henti yang disengaja, bukan cacat yang cukup diperbaiki di aplikasi saja. Android bisa memakai ulang kunci simpan dan aturan gabung yang sama begitu kit bersama punya jalur Android — satu opsi yang sedang kami tinjau adalah Saved Games di Google Play Games, dengan penyimpanan perangkat sebagai cadangan saat tak ada yang masuk atau ponsel sedang offline. Itu masih ditinjau, belum diputuskan, dan sampai saat itu kemajuan Android tetap di perangkat.

## Pertanyaan umum

### Apa yang diperlukan agar Android membawa kemajuan antar ponsel?

Kit bersama perlu jalur awan Android yang mempertahankan kunci simpan dan aturan gabung yang sama; sampai saat itu Android menyimpan kemajuan hanya di perangkat.

### Kenapa papan peringkat tak ada di Android?

Id aplikasi Play Games dan id papan kosong, jadi kode menyembunyikan entri itu alih-alih menampilkan tombol mati.
