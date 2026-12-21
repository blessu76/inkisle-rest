---
title: Warum die Store-Seite „ab 16 Jahren“ sagt
description: Wir haben den Altershinweis von Inkisle auf 16 Jahre und älter festgelegt und anhand des Codes aufgeschrieben, was die App sammelt und was nicht. Kein eigener Server, keine Analyse, kein Werbe-SDK; das einzige Freitextfeld ist der Nickname.
slug: why-the-store-page-says-sixteen-plus
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Alterseinstufung, Datenschutz, Datenerhebung
image_alt: Ein Blatt Papier mit einer großen 16+-Marke und daneben drei kleine, leere Tabletts mit der Beschriftung Konto, Analyse und Werbung.
copy_review: quill 2026-12-11
---

Inkisle ist ein ruhiges Spiel über Inseln und Tinte, doch Ruhe entscheidet keinen Altershinweis. Eine Store-Seite muss beantworten, für wen das Spiel ist, und diese Antwort muss zugleich den Kinderschutzregeln mehrerer Länder standhalten. Wir haben den Hinweis auf 16 Jahre und älter festgelegt und alles entfernt, was in die andere Richtung zeigte. Wir entwickeln Inkisle für iOS. Eine Store-Seite ist noch nicht online.

Im Code gab es wenig zu entfernen. Die zwölf Sprachen der App verwendeten nie die Wörter Kinder, Kids oder Familie, also musste kein Bildschirm neu geschrieben werden — wir haben nur eine Zeile ergänzt, die das Alter nennt, in jeder Sprache. Der Store-Text war das Gegenteil: Er enthielt eine Zeile, die zu einer Kinderkategorie neigte, und wir haben sie so geändert, dass klar dasteht, dass das Spiel nicht für Kinder ist und keine Kids-Kategorie wählt.

## Was die App sammelt und was nicht

Wir haben die Antworten am Code und nicht aus dem Gedächtnis aufgeschrieben, weil das Store-Formular sie als Ja oder Nein verlangt. Nichts erreicht einen Server, den wir betreiben. In der App gibt es kein Konto, keine Anmeldung, kein Analyse-SDK, kein Werbe-SDK und kein Absturz-SDK. Die Kennungen, auf die ein Tracker aus wäre — die Werbe-ID und die diversen Geräte-IDs — werden gar nicht gelesen.

Was es gibt, ist wenig. Der Nickname, den du für die Rangliste eintippst, ist ein Freitext von zwei bis zwölf Zeichen und wird auf dem Gerät gespeichert und, wenn iCloud aktiv ist, in deinem eigenen privaten iCloud-Speicher — nicht bei uns. Unter iOS sendet die Rangliste nur den Punktestand an Game Center; der Nickname geht nie mit. Zahlungen werden, wenn sie kommen, vom Store selbst abgewickelt.

## Das Etikett, das folgt

Apple und Google fragen beide in einem Formular „welche Daten erhebst du“, und unsere ehrliche Antwort lautet: fast keine. Genau das aufzuschreiben ist der Punkt — eine kurze Liste, die wir verteidigen können, ist besser als ein Absatz, den wir nicht verteidigen können. Zwei Stellen könnten später noch einen Altersschritt brauchen: der Freitext-Nickname und Kommentare, falls die Website sie je einschaltet. Wir haben sie notiert und nicht gebaut. Eine offene Frage haben wir ebenfalls zu Protokoll gegeben: Wie die iCloud-Synchronisierung des Nicknames und der Game-Center-Punktestand in den Datenschutz-Etiketten zu beantworten sind, ist noch nicht ganz geklärt und muss vor jeder Einreichung mit den Store-Konsolen abgeglichen werden.

## FAQ

### Sammelt Inkisle meine Daten?

Keine Daten gehen an einen Server, den wir betreiben. Es gibt kein Konto, keine Analyse und kein Werbe-SDK; der Nickname bleibt auf deinem Gerät oder in deinem eigenen iCloud.

### Warum 16 Jahre und älter?

Wir haben eine einzige Altersuntergrenze für das ganze Studio festgelegt und sie in App und Store-Text geschrieben, damit kein Bildschirm nahelegt, das Spiel sei für Kinder.
