---
title: Eine Überspringen-Taste, die verschwand
description: Am hellen Taghimmel des Intros wurde Inkisles Überspringen-Taste dunkel und verschwand hinter den Tempo-Linien. Wir gaben ihr feste helle Schrift auf dunklem Grund und einen Test über fünf Tageszeiten.
slug: a-skip-button-that-vanished
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Intro, Überspringen-Taste, Kontrast, Oberfläche
image_alt: Ein Telefonrahmen mit hellem Taghimmel, über den Tempo-Linien laufen, und einer kleinen klaren Taste in der unteren Ecke, die darüber lesbar bleibt.
copy_review: iris 2026-12-24
published: 2026-12-30T15:41+09:00
---

Das Inkisle-Intro zeigt beim Start einen kurzen Himmel, und gleich darauf erscheint eine Überspringen-Taste in einer Ecke. Die Taste nahm ihre Schrift und ihren Grund aus derselben Himmelspalette, die das Intro nutzte — die Titelfarbe der Palette für die Beschriftung und dieselbe Farbe mit niedriger Deckkraft für den Grund. Wir entwickeln Inkisle für iOS.

Auf den meisten Himmeln funktionierte das. Auf der hellen Tagespalette jedoch ist die Titelfarbe dunkel, sodass die Taste zu dunkler Schrift auf einer fast durchsichtigen Fläche wurde. Die Tempo-Linien des Intros liefen direkt daran vorbei, und die Beschriftung sank in sie hinein. Die Taste war noch da und noch antippbar; sie war nur nicht mehr sichtbar.

Der Fix lässt die Taste der Palette gar nicht mehr folgen. Ihre Beschriftung ist jetzt fest weiß, 15 Punkt und fett, mit Schatten; ihre Fläche ist Schwarz mit 70 Prozent, und sie behält einen dünnen weißen Rand. Die Tippfläche ist mindestens 88 auf 48 logische Pixel, sie liegt ganz oben im Stapel und bleibt mit kleinem Abstand in der unteren Ecke innerhalb des sicheren Bereichs. Nichts davon ändert sich mit der Tageszeit.

Ein Widget-Test prüft die Taste nun über fünf Tageszeiten — Morgendämmerung, Morgen, Tag, Abenddämmerung und Nacht. Für jede stellt er sicher, dass die Beschriftung hell auf dunkel ist, Rand und Größe stimmen, die Taste die oberste Ebene ist und auf dem Bildschirm bleibt. Wir haben den Test zusammen mit dem Fix hinzugefügt.

## FAQ

### Warum verschwand die Überspringen-Taste des Intros?

Sie nutzte die Titelfarbe der Himmelspalette, die am hellen Taghimmel dunkel ist, sodass die Beschriftung in den Grund und die Tempo-Linien dahinter sank.

### Hängt der Fix von der Tageszeit ab?

Nein. Die Taste nutzt jetzt feste helle Schrift auf dunklem Grund, sieht also zu jeder Tageszeit gleich aus.
