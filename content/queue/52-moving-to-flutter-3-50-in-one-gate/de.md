---
title: Mit einem einzigen Tor auf ein neues Flutter umziehen
description: Inkisle läuft auf einem geteilten App-Kit. Als die Werkzeugkette auf Flutter 3.50.1 wechselte, haben wir nicht einfach aktualisiert und gehofft. Wir setzten ein Abnahmetor und ließen den Kit-Sprung mitfahren.
slug: moving-to-flutter-3-50-in-one-gate
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Flutter, App-Kit, Aktualisierung, Tests
image_alt: Zwei übereinanderliegende Papierbögen, der untere mit einem alten Versionsnamen beschriftet, und eine einzelne dicke Torlinie quer über beide.
copy_review: quill 2026-12-11
---

Inkisle ist keine einzelne, für sich stehende Codebasis. Das Spiel sitzt auf einem geteilten App-Kit, das mehrere Apps nutzen, und das Kit sitzt wiederum auf Flutter selbst. Bewegt sich eine Werkzeugkette, bewegt sich alles darüber mit, und der riskante Teil ist nie die Versionsnummer — es ist das, was sich still darunter ändert. Wir entwickeln Inkisle für iOS und Android.

Also haben wir die beiden Umzüge aneinandergebunden, statt sie nacheinander zu machen. Ein Sprung auf Flutter 3.50.1 und eine Kit-Änderung hingen an einem einzigen Satz von Abnahmekriterien: das grüne Tor besteht, das Nickname-Blatt sieht hell und dunkel richtig aus, ein Build überschreibt den Spielstand eines älteren Builds ohne Fortschrittsverlust, und das Android-Release-Bundle besteht eine Prüfung seiner Punktdateien. Eine Liste, einmal geprüft, bevor einer der beiden Umzüge als erledigt zählte.

Wir gingen von zwei bekannten Zuständen aus, nicht von einer Vermutung. Ein Zweig war das ältere Paar — Build 24 auf Kit 0.5.0. Der andere war der Build, der auf einem neueren Kit, dem mit iCloud und Game Center, bereits eine TestFlight-Runde bestanden hatte. Zwischen ihnen zu wählen ist die eigentliche Entscheidung; die Versionsnummern beschreiben sie nur.

## Was das Tor tatsächlich fängt

In einem ersten Durchgang prüften wir den Kandidaten, indem wir die Dart-Analyse laufen ließen und für einen iPhone-Simulator mit 375 Punkten bauten, wo wir einen Nickname und einen Eins-gegen-eins-Rekord speicherten und wieder auslasen. Genau solche Prüfungen bricht ein Versionssprung gern still — nicht die Kompilierung, sondern die kleinen erinnerten Dinge. Der Sinn eines einzigen Tors ist, dass der Fehler an einem Ort, in einem Moment gefunden wird, statt Tage später als Spielstand aufzutauchen, der nicht lädt.

Wir schreiben dies, während die Prüfung noch läuft, also sagen wir es offen: Die Kriterien stehen, die ersten Durchgänge sind grün, und die letzten beiden — der Fall des überschriebenen Spielstands und die Bundle-Prüfung von Android — sind noch zu bestätigen, bevor wir es fertig nennen. Wir veröffentlichen lieber das Tor so, wie es ist, als eine Version anzukündigen, die wir noch nicht fertig bewiesen haben.

## FAQ

### Warum Flutter und das Kit zusammen anheben?

Weil das Risiko in dem liegt, was sich darunter ändert, nicht in der Versionsnummer. Ein einziges Abnahmetor deckt beide Umzüge auf einmal ab.

### Was prüft das Tor?

Das grüne Tor, das Nickname-Blatt in Hell und Dunkel, ob ein alter Spielstand einen neuen Build übersteht, und die Punktdatei-Prüfung des Android-Bundles.
