---
title: Wenn eine temporäre Audiodatei verschwindet
description: Inkisle prüft temporäre Audiodateien jetzt vor der Wiedergabe und erstellt eine fehlende Datei bei Bedarf neu.
slug: when-a-temporary-sound-file-disappears
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Spielaudio, Soundeffekte, Meeresgeräusche, temporäre Dateien
image_alt: Ein Pfeil führt vom gepunkteten Umriss einer Datei zu einem durchgezogenen Dateisymbol mit einer Wellenform.
copy_review: iris 2026-11-29
published: 2026-11-30T17:15+09:00
---

Inkisle spielt Soundeffekte und Meeresgeräusche aus temporären WAV-Dateien ab. Das Spiel merkte sich bisher den Speicherort einer Datei und nutzte denselben Pfad erneut. Verschwand die Datei während des Spiels, zeigte der gespeicherte Pfad weiter an dieselbe Stelle. Die nächste Wiedergabe konnte aber scheitern.

Wir entwickeln Inkisle für iOS.

## Vor der Wiedergabe nachsehen

Bevor das Spiel einen Pfad erneut verwendet, prüft es jetzt, ob die Datei noch da ist. Fehlt sie, schreibt es sie erneut. Bei den Meeresgeräuschen läuft dieselbe Prüfung vor jedem neuen Schleifendurchlauf. Treffen nach dem Verschwinden der Datei zwei Anfragen für denselben Effekt gleichzeitig ein, reicht ein einziger Schreibvorgang für beide.

## Eine Datei absichtlich löschen

Im Test löschten wir eine Effektdatei und prüften, ob die nächste Anfrage sie neu erstellt und an einen Testplayer übergibt. Wir entfernten auch die Datei mit den Meeresgeräuschen zwischen zwei Durchläufen und kontrollierten den nächsten. Die Tests prüfen die Wiederherstellung der Dateien und die Anfragen an den Player. Wie oft das auf einem Handy passiert und wie die Wiederherstellung dort klingt, muss noch auf einem Gerät geprüft werden.

## Häufige Fragen (FAQ)

### Wann schreibt das Spiel eine fehlende Audiodatei erneut?

Es schreibt sie erneut, sobald ein Effekt oder ein weiterer Durchlauf der Meeresgeräusche die Datei braucht.

### Was haben die Tests geprüft?

Sie haben geprüft, ob die Datei neu erstellt wurde und ob die nächste Anfrage den Testplayer erreichte.
