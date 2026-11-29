---
title: Platz für die Namen der Seegebiete
description: Auf schmalen Seekarten schien die gepunktete Route durch manche Gebietsnamen. In der Routenebene bleibt nun eine Lücke, die sich der Größe des Titels anpasst.
slug: making-room-for-sea-names
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Seekarte, Kartengestaltung, Gebietsnamen, Darstellung
image_alt: Zwei Inselmarkierungen sind durch eine gepunktete Route verbunden, die um die angedeuteten Zeilen des Gebietstitels herum unterbrochen ist.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

Auf der Seekarte von Inkisle verbindet eine Route die Level. Bei geringer Bildschirmbreite verläuft die Strecke aus einem Seegebiet manchmal direkt hinter dessen Namen. Die Schrift lag bereits über der Route, doch zwischen den Buchstaben waren noch Punkte zu sehen.

Wir entwickeln Inkisle für iOS.

## Eine Lücke, die zur Schrift passt

Die Karte misst den Titel mit demselben Schriftstil, Skalierungsfaktor und verfügbaren Platz wie beim Zeichnen. In der Routenebene bleibt dieser Bereich mit einem weichen Rand frei. Inseln und Wasser bleiben dort sichtbar, und auf der anderen Seite setzt sich die Route fort.

## Auf der Suche nach einzelnen Pixeln

Im Widget-Test zeichneten wir denselben Kartenausschnitt erst mit einer durchgezogenen und dann mit einer gepunkteten Route. Wir verglichen die Pixel unter dem Titel an der Stelle, an der die Route verlaufen würde. Der Test deckt Koreanisch und Englisch bei 320, 375 und 440 Pixeln Breite ab. Er prüft die Darstellung im Testlayout. Wie sich die Karte auf einem Handy in der Hand lesen lässt, muss separat geprüft werden.

## Häufige Fragen (FAQ)

### Was ändert sich auf der Seekarte?

Die Route lässt um den Gebietstitel eine Lücke. Inseln und Wasser bleiben dort sichtbar.

### Welche Breiten deckt der Widget-Test ab?

Er deckt 320, 375 und 440 Pixel auf Koreanisch und Englisch ab.
