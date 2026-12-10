---
title: Androidにはまだクラウドがない
description: iOSではInkisleは進行をiCloudに保存します。Androidでは同じコードが端末内保存に戻り、共通キットにAndroid経路ができるまで順位表は隠れます。
slug: no-cloud-on-android-yet
lang: ja
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, 順位表
image_alt: 2台のスマートフォンの輪郭 — 一方はクラウドにつながり、もう一方は単独で立っています — の横に空のスコアボード枠。
copy_review: quill 2026-12-11
---

Inkisleは進行を1つの共通コードで保存します。iOSではそのコードがiCloudに支えられた保存先をゲームに渡すため、進行・言語とニックネームの設定・無料Inkの残高が同じAppleアカウントで別の端末に引き継がれます。Androidでは同じ呼び出しが、すべてを端末内に置く保存先を返します。InkisleはiOSとAndroidの両方に向けて開発中です。

順位表も同じ仕組みです。iOSはGame Centerでスコアを送ります。Androidではコードがスコア保存先を求めると、何もしない保存先が返ります。Play GamesのアプリIDとボードIDもまだ空なので、順位表の画面は動かないボタンを見せる代わりに隠れます。

これはアプリだけ直せばよい欠陥ではなく、意図した停止点です。共通キットにAndroid経路ができれば、Androidも同じ保存キーと同じ統合規則を使えます。検討中の候補の一つはGoogle Play Gamesの保存ゲームで、サインインしていないときやオフラインのときは端末内保存に切り替えます。これはまだ検討中で確定ではなく、それまではAndroidの進行は端末内にとどまります。

## FAQ

### Androidで端末間をまたいで進行を引き継ぐには何が必要ですか?

共通キットが、同じ保存キーと統合規則を保つAndroidのクラウド経路を持つ必要があります。それまではAndroidの進行は端末内だけに残ります。

### Androidに順位表がないのはなぜですか?

Play GamesのアプリIDとボードIDが空なので、コードは動かないボタンの代わりにその項目を隠します。
