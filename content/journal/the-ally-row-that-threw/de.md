---
title: Die Verbündeten-Zeile, die auf der letzten See abstürzte
description: Akt 30 von Inkisle führt Bündnisse ein. Als die neuen Akte auf die Hauptlinie kamen, suchte eine kleine Zeile, die deine Verbündeten auflistet, das Team des Spielers auf die falsche Weise und stürzte im ersten Bild ab. Hier ist die Ein-Zeilen-Korrektur und warum sie ein grünes Testtor überstand.
slug: the-ally-row-that-threw
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Bündnis, Fehler, Engine, Tests
image_alt: Zwei befreundete Inselformen, durch eine kurze durchgezogene Linie verbunden, mit einer kleinen Markierung darüber.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

Akt 30 ist der Akt, in dem Inkisle Bündnisse einführt: Wenn zwei Seiten befreundet sind, zählen ihre Inseln als eine Seite, und eine Stufe lässt sich gewinnen, indem du die Hälfte des Bretts hältst. Die neuen Akte auf die Hauptlinie zu bringen hieß, Bündnisse durch die schon vorhandenen Teile des Spiels zu verdrahten, und einer dieser Teile brach. Inkisle wird für iOS entwickelt.

## Was brach

Der Kampfbildschirm hält eine kleine Zeile, die zeigt, welche Seiten befreundet sind. Um die Zeile eines Sitzes zu füllen, sucht sie das Team dieses Sitzes. Sitze werden ab eins gezählt, und Sitz eins ist der Spieler. Die Suche für jeden anderen Sitz durchläuft die Liste der Computerspieler, aber Sitz eins hat keinen Computerspieler hinter sich, also fand die übliche Frage nach dem Team von Sitz eins nichts und warf im ersten Bild, in dem ein Brett gezeichnet wurde, einen Fehler. Die Stufen des Akts waren auf ihrem eigenen Zweig gebaut worden, wo sie geprüft wurden, aber die Verbindung mit dem geteilten Bildschirm legte die Lücke offen.

## Die Korrektur

Eine Zeile. Bevor der Code unter den Computerspielern sucht, prüft er jetzt, ob der Sitz der des Spielers ist: Ist er es, gibt er direkt das Team des Spielers zurück, und nur sonst sucht er unter den Computerspielern. Die Karte und die Zwei-Spieler-Regeln bleiben unberührt, und die alten Akte behalten ihr Verhalten.

## Warum ein grünes Tor es nicht fing

Das ist der ehrliche Teil. Das Team hatte ein grünes Testtor, das auf dem Zweig des Akts selbst und erneut auf der zusammengeführten Linie bestand, und trotzdem erreichte der Fehler den geteilten Bildschirm. Die Tests des Tors für die neuen Akte trieben die Spiel-Engine direkt, durch die Regeln und die Bots, aber nicht durch das Zeichnen des Bildschirms, auf dem die Zeile lebt, also wurde die werfende Zeile nie von einem Test ausgeführt. Auch in dieser Änderung haben wir keinen Bildschirmtest dafür ergänzt; die Korrektur kam aus dem Lesen des Codes während der Zusammenführung. Das ist eine echte Grenze dessen, was das Tor schützt: Es deckt Regeln und Balance gut ab, Bildschirme weniger.

## Was wir nicht geprüft haben

Die Korrektur wurde geprüft, indem die zusammengeführte Linie baut und ihre Regeltests bestehen, nicht indem Akt 30 auf einem Telefon geöffnet wurde. Wir haben auch keinen Test ergänzt, der den ursprünglichen Absturz gefangen hätte, also könnte dieselbe Fehlerklasse wieder über einen Bildschirmpfad durchrutschen. Wir vermerken das hier, statt zu behaupten, das Tor decke es nun ab.

## FAQ

### Was verursachte den Absturz in Akt 30 von Inkisle?

Eine Zeile im Kampfbildschirm suchte das Team des Spielers so, wie sie das eines Computerspielers suchte, und der Spieler hat keinen Computerspieler hinter sich, also warf sie im ersten Bild einen Fehler.

### Wurde er von einem Test gefangen?

Nein. Die Regeln des Akts waren getestet, aber die Bildschirmzeile, in der der Absturz lag, wurde nicht von einem Test angetrieben, also ließ ein grünes Tor sie auf die zusammengeführte Linie durch.
