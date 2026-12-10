---
title: Todavía sin nube en Android
description: En iOS, Inkisle guarda el progreso en iCloud. En Android, el mismo código recurre solo al dispositivo, y la clasificación se oculta hasta que el kit compartido tenga una ruta para Android.
slug: no-cloud-on-android-yet
lang: es
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, clasificación
image_alt: Dos contornos de teléfono, uno conectado a una nube y otro solo, junto a un marco de marcador vacío.
copy_review: quill 2026-12-11
---

Inkisle guarda el progreso con una sola pieza de código compartido. En iOS esa pieza entrega al juego un almacén respaldado por iCloud, así que el progreso, la elección de idioma y apodo y el saldo de Ink gratuito siguen a la misma cuenta de Apple en otro dispositivo. En Android la misma llamada devuelve un almacén que lo guarda todo en el teléfono. Estamos desarrollando Inkisle para iOS y Android.

La clasificación sigue el mismo patrón. iOS envía las puntuaciones por Game Center. En Android el código pide un destino de puntuaciones y recibe uno que no hace nada, y el id de la app de Play Games y los ids de tabla siguen vacíos, así que la pantalla de clasificación se oculta en lugar de mostrar un botón que no puede funcionar.

Este es un punto de parada deliberado, no un fallo que se arregle solo en la app. Android podrá reutilizar las mismas claves de guardado y las mismas reglas de fusión cuando el kit compartido tenga una ruta para Android — una opción que estamos revisando es Saved Games de Google Play Games, con el almacén del dispositivo como respaldo cuando nadie ha iniciado sesión o el teléfono no tiene conexión. Eso sigue en revisión, no decidido, y hasta entonces el progreso de Android se queda en el dispositivo.

## Preguntas frecuentes

### ¿Qué haría falta para que Android lleve el progreso entre teléfonos?

El kit compartido necesitaría una ruta de nube para Android que mantenga las mismas claves de guardado y reglas de fusión; hasta entonces Android guarda el progreso solo en el dispositivo.

### ¿Por qué falta la clasificación en Android?

El id de la app de Play Games y los ids de tabla están vacíos, así que el código oculta la entrada en vez de mostrar un botón muerto.
