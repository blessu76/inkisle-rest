---
title: Ein Klang, der dem Stummschalter folgt
description: Wir sind den Weg von Klang und Vibration in Inkisle von Ende zu Ende gegangen und haben keinen Fehler gefunden. Auf dem iPhone folgt der Klang bewusst dem Stummschalter, und die Vibration hat keine eigene Einstellung.
slug: sound-follows-the-silent-switch
lang: de
translation_of: en
category: making-of
keywords: Inkisle, Klang, Haptik, Stummschalter
image_alt: Ein Telefon mit auf stumm gestelltem Schalter, daneben ein kleines durchgestrichenes Lautsprechersymbol und eine sanfte Vibrationsmarke.
copy_review: quill 2026-12-08
---

Ein Spieler sagte uns, Klang und Vibration fehlten, obwohl beide eingeschaltet waren. Bevor wir etwas änderten, sind wir den ganzen Weg in Inkisle nachgegangen — vom Schalter in den Einstellungen über den gespeicherten Wert bis dorthin, wo ein Klang abgespielt wird und wo die Vibration auslöst — und der Weg war von Ende zu Ende intakt. Wir fanden keinen Fehler, den man im Code beheben müsste. Wir entwickeln Inkisle für iOS.

Auf dem iPhone nutzt der Klang die Audio-Kategorie ambient, die bewusst dem Stummschalter folgt: Ist das Telefon stumm, bleiben die Effekte leise. Das ist die wahrscheinlichste Antwort auf „Ich habe den Klang eingeschaltet und nichts gehört", und es ist eine Produktentscheidung, kein Fehler. Die Vibration ist ein einzelner mittlerer Impuls beim Einnehmen einer Insel, immer an, ohne eigene Einstellung.

Eine Lücke haben wir aber geschlossen: Die Zeile, die die Einnahme-Vibration auslöst, hatte keinen Test, eine spätere Änderung hätte die Verbindung also leise kappen können. Jetzt hat sie einen. Ob die Vibration einen eigenen Schalter verdient und ob der Klang den Stummschalter ignorieren sollte, sind Entscheidungen, die wir offen gelassen haben — beide würden den Text auf dem Einstellungsbildschirm ändern, gehören also zusammen.

## FAQ

### Warum gibt es keinen Klang, wenn das Telefon stumm ist?

Die Effekte nutzen die Audio-Kategorie ambient, die bewusst dem Stummschalter folgt.

### Gibt es eine Einstellung für die Vibration?

Nein. Sie ist ein einzelner mittlerer Impuls beim Einnehmen, immer an, ohne eigene Einstellung.
