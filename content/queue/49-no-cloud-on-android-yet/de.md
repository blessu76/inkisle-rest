---
title: Noch keine Cloud unter Android
description: Unter iOS speichert Inkisle den Fortschritt in iCloud. Unter Android weicht derselbe Code auf das Gerät allein aus, und die Rangliste bleibt verborgen, bis das gemeinsame Kit einen Android-Weg bekommt.
slug: no-cloud-on-android-yet
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, Rangliste
image_alt: Zwei Telefonumrisse, einer mit einer Cloud verbunden, einer allein stehend, daneben ein leerer Punkttafel-Rahmen.
copy_review: quill 2026-12-08
---

Inkisle speichert den Fortschritt mit einem einzigen gemeinsamen Codestück. Unter iOS übergibt dieses Codestück dem Spiel einen Speicher, der auf iCloud aufsetzt, sodass Fortschritt, Einstellungen und der Gratis-Ink-Stand demselben Apple-Konto auf ein anderes Gerät folgen. Unter Android liefert derselbe Aufruf einen Speicher, der alles auf dem Telefon behält. Wir entwickeln Inkisle für iOS.

Die Rangliste folgt demselben Muster. iOS sendet Punkte über Game Center. Unter Android fragt der Code nach einem Punkte-Ziel und bekommt eines, das nichts tut, und die Play-Games-App-ID und die Board-IDs sind noch leer, deshalb bleibt der Ranglistenbildschirm verborgen, statt eine Taste zu zeigen, die nicht funktionieren kann.

Das ist ein bewusster Haltepunkt, kein Fehler, den man allein in der App behebt. Android kann dieselben Speicherschlüssel und dieselben Zusammenführungsregeln wiederverwenden, sobald das gemeinsame Kit einen Android-Weg hat — am wahrscheinlichsten Google Play Games Saved Games, mit dem Gerätespeicher als Rückfall, wenn niemand angemeldet ist oder das Telefon offline ist. Bis dahin bleibt der Android-Fortschritt auf dem Gerät.

## FAQ

### Synchronisiert Android den Fortschritt in die Cloud?

Nein. Unter Android hält der gemeinsame Code den Fortschritt nur auf dem Gerät.

### Warum fehlt die Rangliste unter Android?

Die Play-Games-App-ID und die Board-IDs sind leer, deshalb verbirgt der Code den Eintrag, statt eine tote Taste zu zeigen.
