---
title: Android 目前還沒有雲端
description: 在 iOS 上,Inkisle 把進度存在 iCloud。在 Android 上,同一份程式碼退回只存裝置,而共用套件長出 Android 路徑之前,排行榜會保持隱藏。
slug: no-cloud-on-android-yet
lang: zh-Hant
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, 排行榜
image_alt: 兩個手機輪廓 —— 一個連向雲端,一個獨自站著 —— 旁邊是一個空的計分板框。
copy_review: quill 2026-12-11
---

Inkisle 用同一份共用程式碼儲存進度。在 iOS 上,那份程式碼把一個以 iCloud 為後盾的儲存交給遊戲,所以進度、語言與暱稱的選擇和免費 Ink 餘額會跟著同一個 Apple 帳號帶到另一台裝置。在 Android 上,同一個呼叫回傳的儲存把一切留在手機上。Inkisle 正在為 iOS 與 Android 開發中。

排行榜也是同一套模式。iOS 透過 Game Center 送出分數。在 Android 上,程式碼要求一個分數接收端,得到的是什麼都不做的一個,而且 Play Games 應用程式 ID 與看板 ID 仍是空的,所以排行榜畫面會保持隱藏,而不是顯示一顆無法運作的按鈕。

這是有意的停止點,不是只靠應用程式就能修好的缺陷。等共用套件長出 Android 路徑後,Android 就能重用同樣的存檔鍵與同樣的合併規則 —— 我們正在評估的一個選項是 Google Play Games 存檔遊戲,未登入或離線時則退回裝置儲存。這仍在評估中、尚未定案,在那之前,Android 的進度留在裝置上。

## 常見問題

### 要讓 Android 在手機之間帶著進度走,需要什麼?

共用套件需要一條 Android 雲端路徑,並保留同樣的存檔鍵與合併規則;在那之前,Android 只把進度留在裝置上。

### 為什麼 Android 沒有排行榜?

Play Games 應用程式 ID 與看板 ID 是空的,所以程式碼會隱藏該項目,而不是顯示一顆失效的按鈕。
