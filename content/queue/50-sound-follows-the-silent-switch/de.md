---
title: Ein Klang, der dem Stummschalter folgt
description: Eine interne Anfrage hat uns veranlasst zu prüfen, ob Inkkisles Klang- und Vibrations-Einstellungen wirken. Wir sind den Weg von Ende zu Ende gegangen und haben keinen Fehler gefunden. Auf dem iPhone folgt der Klang bewusst dem Stummschalter, und die Vibration hat keine eigene Einstellung.
slug: sound-follows-the-silent-switch
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Klang, Haptik, Stummschalter
image_alt: Ein Telefon mit auf stumm gestelltem Schalter, daneben ein kleines durchgestrichenes Lautsprechersymbol und eine sanfte Vibrationsmarke.
copy_review: quill 2026-12-11
---

Eine interne Anfrage bat uns zu prüfen, ob Inkkisles Klang- und Vibrations-Einstellungen wirklich bis zu Lautsprecher und Motor durchkommen — mit dem Hinweis, dass eingeschaltete Einstellungen in manchen Spielen weiterhin nichts zu bewirken schienen. Bevor wir etwas änderten, sind wir den ganzen Weg in Inkisle nachgegangen — vom Schalter in den Einstellungen über den gespeicherten Wert bis dorthin, wo ein Klang abgespielt wird und wo die Vibration auslöst — und der Weg war von Ende zu Ende intakt. Wir fanden keinen Fehler, den man im Code beheben müsste. Wir entwickeln Inkisle für iOS.

Auf dem iPhone nutzt der Klang die Audio-Kategorie ambient, die bewusst dem Stummschalter folgt: Ist das Telefon stumm, bleiben die Effekte leise. Das ist die wahrscheinlichste Antwort auf „Ich habe den Klang eingeschaltet und nichts gehört", und es ist eine Produktentscheidung, kein Fehler. Die Vibration ist ein einzelner mittlerer Impuls beim Einnehmen einer Insel, immer an, ohne eigene Einstellung — es gibt also gar keine Vibrations-Einstellung, die fehlschlagen könnte.

Eine Lücke haben wir aber geschlossen: Die Zeile, die die Einnahme-Vibration auslöst, hatte keinen Test, eine spätere Änderung hätte die Verbindung also leise kappen können. Jetzt hat sie einen. Zwei Fragen sind geklärt statt offen gelassen. Der Klang folgt dem Stummschalter weiterhin — deshalb steht es schon so auf dem Einstellungsbildschirm — und ein Vibrations-Schalter liegt auf der Vorabliste, um später mit dieser Formulierung ergänzt zu werden.

## FAQ

### Warum gibt es keinen Klang, wenn das Telefon stumm ist?

Die Effekte nutzen die Audio-Kategorie ambient, die bewusst dem Stummschalter folgt.

### Gibt es eine Einstellung für die Vibration?

Nein. Sie ist ein einzelner mittlerer Impuls beim Einnehmen, immer an, ohne eigene Einstellung.
