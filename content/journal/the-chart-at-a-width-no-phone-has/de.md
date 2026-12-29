---
title: Die Karte in einer Breite, die kein Telefon hat
description: Inkisle hat keinen Web-Build und keinen Querformatmodus, also haben wir seine Karte in einem Test bei 1280 Pixeln gezeichnet und die Zahlen gelesen, um zu prüfen, wie sie sich auf einem sehr breiten Bildschirm verhält. Kein Code änderte sich; ein Test wurde ergänzt.
slug: the-chart-at-a-width-no-phone-has
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Seekarte, Layout, Tests, breite Bildschirme
image_alt: Eine breite Karte mit einer einzigen Reihe ausgebreiteter Inselformen und je einer gestrichelten Randlinie an beiden Seiten.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

Inkisles Seekarte ist für ein einhändig hochkant gehaltenes Telefon gemacht, und in dieser Form kommt die App auch nur heraus: kein Web-Build, kein Querformatmodus. Als also die Frage aufkam, wie die Karte auf einem sehr breiten Bildschirm aussähe, waren die üblichen Werkzeuge nicht verfügbar — es gab kein Fenster, um sie zu öffnen. Wir beantworteten sie, indem wir die Karte in einem Test bei einer Breite von 1280 Pixeln zeichneten und die Zahlen lasen. Inkisle wird für iOS entwickelt.

## Warum ein Test

Ein Test kann einen Bildschirm in jeder Größe auslegen, sogar in einer, die kein unterstütztes Gerät hat. Wir setzten die Karte auf 1280 mal 900 logische Pixel, luden einen Spielstand mit allen vierzehn Meeren abgeschlossen und nutzten eine abgerundete fette Schrift für die Beschriftungen. Diese Breite ist breiter als jedes Telefon und als ein üblich gehaltenes Tablet, sie fordert das Layout also stärker als ein echtes Gerät. Derselbe Test führt die Karte auch bei 768 Pixeln aus, sodass beide nebeneinander geprüft werden.

## Was wir sahen

Zwei Dinge, beide zum breiten Fall.

- **Die Knoten bleiben drinnen.** Die Karte legt ihre Stufen in Reihen mit festem vertikalem Abstand aus, ein seitliches Ausbreiten lässt sie also weder überlappen noch abschneiden. Eine numerische Prüfung bestätigt, dass der Mittelpunkt jedes Knotens samt seiner Tippfläche bei 1280 wie bei 768 innerhalb der linken und rechten Ränder bleibt.
- **Die Knoten breiten sich aus, sie stoßen nicht zusammen.** Weil der Reihenabstand gleich bleibt, gibt ein breiter Bildschirm demselben Layout nur mehr Raum an den Seiten. In der breiten Aufnahme überlappte nichts und wurde nichts abgeschnitten.

## Was wir ergänzt haben

Eine kleine Testdatei mit drei Prüfungen — die beiden numerischen Randprüfungen oben und eine Darstellung der ganzen Karte bei 1280, die sicherstellt, dass jeder Knoten in einer nicht-weißen Farbe gezeichnet wird und nichts geworfen hat. Es gibt keinen Sichtvergleich mit einem gespeicherten Bild, weil ein einziger Zahlensatz für ein Layout ohne feste Grafik genügt. Kein Spielcode änderte sich dafür, die Änderung ist also nur ein Test.

## Was wir nicht geprüft haben

Die Testschrift ist ein Klotz, also erscheinen koreanische und andere nicht-lateinische Beschriftungen in der Aufnahme als gefüllte Formen; Zahlen und lateinische Buchstaben sind die echte Schrift. Die Darstellung ist ein Test, kein echtes Fenster, und wir haben die Karte in dieser Breite nicht auf einem echten Tablet oder Telefon geöffnet. Und diese Prüfungen sind nicht im täglichen Tor — in der Testumgebung laufen die schwersten Fälle nur auf Anfrage, also könnte eine Regression im sehr breiten Layout noch durchrutschen, wenn sie niemand ausführt.

## FAQ

### Funktioniert Inkisles Karte auf einem breiten Bildschirm?

In einem Test breitet sich ihr Layout zur Seite aus und bleibt auf einem sehr breiten Bildschirm innerhalb der Ränder, aber Inkisle kommt für hochkant gehaltene Telefone heraus, ohne Querformatmodus und ohne Web-Build.

### Hat das Spielcode geändert?

Nein. Es ergänzte einen Test, der die Karte bei 1280 und 768 Pixeln zeichnet; das Spiel selbst blieb unberührt.
