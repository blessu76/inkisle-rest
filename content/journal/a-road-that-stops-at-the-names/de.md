---
title: Ein Weg, der vor dem Namen der See endet
description: Auf Inkisles Seekarte lief der Weg aus einer See geradewegs durch den Titel dieser See. Wir haben die Routenlinie höflich hinter den Namen zurücktreten lassen und einen Pixeltest ergänzt, der sie schützt.
slug: a-road-that-stops-at-the-names
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Seekarte, Route, Zeichenreihenfolge, Kontrast
image_alt: Eine gepunktete Routenlinie, die von einer Insel zum Titel einer See aufsteigt und kurz vor den Buchstaben endet.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

Inkisles Seekarte ist ein langer Weg aus Stufen, die in Seen gruppiert sind. Jede See hat oben einen Titel. Eine Routenlinie verlässt die oberste Insel einer See und läuft gerade nach oben, und auf einem schmalen Telefon lief diese Linie mitten durch den Namen der See. Der Name war noch lesbar — die Buchstaben wurden darüber gezeichnet —, aber die gepunktete Linie, die durch die Lücken zwischen den Buchstaben schien, sah nach einem Fehler aus, und das war sie auch. Inkisle wird für iOS entwickelt.

## Was tatsächlich falsch war

Der Titel wurde bereits in der Schichtreihenfolge über der Route gezeichnet, es war also nicht so, dass der Weg den Text bedeckte. Das Problem war, dass der Titel keinen Untergrund hatte: Die meisten Seeüberschriften sitzen auf einer kleinen Papierplatte, die schlichten aber nicht, also schien der Weg durch den Raum um jeden Buchstaben. Die Route, die eine See verlässt, steigt von der höchsten Insel dieser See auf und kreuzt die Überschrift, was auf Telefonbreite bei bestimmten Seen wie 22, 2-3, 5-4 und 14-4 passiert.

## Die Korrektur

Wir messen den Platz des Titels mit derselben Schrift, Größe und denselben Seitenrändern wie die Überschrift, mit etwas Abstand, und löschen dann die Route innerhalb dieses Platzes. Die Inseln bleiben unberührt; nur die Route wird in eine eigene Schicht gezeichnet, und jede gemessene Stelle wird mit einer weichen, verwischten Kante aus dieser Schicht gestanzt, sodass die Linie kurz vor den Buchstaben verblasst, statt hart abgeschnitten zu werden. Ist eine Story-Karte geöffnet, wird die Überschrift ausgeblendet, dann braucht es keine Stanzung. Sonst hat sich an der Überschrift nichts geändert — ihre Farben, ihre Platte auf Papierseen, ihr Platz.

## Der Test

Ein Test prüft das jetzt direkt. Für eine Reihe von Seen und zwei Breiten bestätigt er, dass der Titel „abgeschlossen“ innerhalb des gestanzten Platzes liegt, und auf Seen, wo die Route unter dem Titel verläuft, zeichnet er dieselben Pixel zweimal, mit und ohne den Weg, und verlangt null abweichende Pixel unter den Buchstaben. Vor der Korrektur war diese Zahl nicht null; danach ist sie es. Die Änderung wurde auf der aktuellen Hauptlinie vorgenommen, die Korrektur sitzt also auf dem neuesten Code.

## Was wir nicht geprüft haben

Die Korrektur wurde nur mit Testrendern geprüft, bei denen die Schrift ein Klotz ist, und nur bei zwei Breiten und zwei Sprachen. Auf einem breiten Bildschirm (ein iPad im Querformat) läuft die Route stattdessen am Titel vorbei; wir haben bestätigt, dass dieses Layout weiterhin seinen eigenen Test besteht, es aber nicht neu aufgenommen. Bei sehr schmaler Breite (320) kann ein englischer Titel, der auf zwei Zeilen umbricht, noch den Rand der obersten Insel berühren; dieses Layout ist älter als diese Änderung und hier außerhalb des Rahmens. Auf einem echten Telefon haben wir es nicht angesehen.

## FAQ

### Warum lief eine gepunktete Linie über den Seenamen auf Inkisles Karte?

Die Route, die eine See verlässt, stieg von ihrer höchsten Insel auf und kreuzte die Überschrift, und die schlichten Überschriften hatten keinen Untergrund, der sie verdeckte. Jetzt wird die Linie dort gelöscht, wo der Titel sitzt.

### Haben sich die Inseln bewegt?

Nein. Nur die Zeichnung der Routenlinie hat sich geändert; die Positionen der Inseln, die Farben und die Überschrift selbst sind gleich.
