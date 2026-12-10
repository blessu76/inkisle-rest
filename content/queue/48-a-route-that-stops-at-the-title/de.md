---
title: Eine Route, die am Titel endet
description: Auf der Seekarte lief eine Routenlinie durch den Titel des Seegebiets. Wir haben sie gekürzt, sodass die Linie kurz vor den Worten abreißt.
slug: a-route-that-stops-at-the-title
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Seekarte, Zeichnen, Oberfläche
image_alt: Eine gepunktete Routenlinie, die von einer Insel aufsteigt und kurz vor einer Überschrift endet und darüber wieder erscheint.
copy_review: quill 2026-12-08
---

Auf der Karte von Inkisle hat jedes Seegebiet oben eine Überschrift, und eine gepunktete Routenlinie führt aus dem Gebiet zum nächsten. In manchen Gebieten lief die Route gerade nach oben durch die Überschrift, sodass die Punkte die Worte kreuzten. Wir zeichneten die Überschrift zwar über die Linie, aber die Überschrift hatte keinen Hintergrund, also blieb die Linie zwischen den Buchstaben sichtbar. Wir entwickeln Inkisle für iOS.

Die Korrektur misst die Überschrift mit demselben Textstil, derselben Textskalierung und Breite wie die Karte, zeichnet die Route dann in eine eigene Ebene und schneidet genau diese Form mit einer weichen Kante daraus heraus. Die Inseln bleiben unberührt, und die Route reißt jetzt kurz vor dem Titel ab und setzt darüber fort. Wenn die Story-Karte eines Gebiets offen und die Überschrift verborgen ist, wird der Ausschnitt ebenfalls nicht gezeichnet.

Ein Test zeichnet jedes Gebiet bei Telefonbreiten von 320, 375 und 440 logischen Pixeln auf Koreanisch und Englisch. Wo eine Route unter einem Titel durchläuft, zeichnet er dieselbe Stelle zweimal — einmal mit verborgener, einmal mit sichtbarer Route — und die Pixel unter dem Titel müssen übereinstimmen. Der Test schlug mit dem alten Code fehl und besteht jetzt, und acht verwandte Kartentests bestehen weiterhin.

## FAQ

### Warum kreuzte die Route den Titel?

Die Überschrift wurde über die Linie gezeichnet, hatte aber keinen Hintergrund, sodass die Punkte zwischen den Buchstaben sichtbar waren.

### Wie ist es jetzt behoben?

Die Route wird in eine eigene Ebene gezeichnet und die Form der Überschrift mit einer weichen Kante daraus entfernt.
