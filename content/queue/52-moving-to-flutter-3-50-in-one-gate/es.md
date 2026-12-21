---
title: Pasar a un Flutter nuevo con una sola puerta
description: Inkisle corre sobre un kit de app compartido. Cuando la cadena de herramientas pasó a Flutter 3.50.1, no actualizamos y rezamos. Fijamos un único criterio de aceptación y dejamos que el cambio del kit subiera con él.
slug: moving-to-flutter-3-50-in-one-gate
lang: es
translation_of: en
category: making-of
keywords: Inkisle, Flutter, kit de app, actualización, pruebas
image_alt: Dos hojas de papel apiladas, la de abajo etiquetada con una versión antigua, y una sola línea de puerta gruesa que cruza ambas.
copy_review: quill 2026-12-11
---

Inkisle no es un único código que se sostiene solo. El juego se apoya en un kit de app compartido que usan varias aplicaciones, y el kit se apoya a su vez en Flutter. Cuando una cadena de herramientas se mueve, todo lo que hay encima se mueve con ella, y la parte arriesgada nunca es el número de versión: es lo que cambia en silencio por debajo. Estamos desarrollando Inkisle para iOS y Android.

Así que atamos los dos movimientos en lugar de hacerlos de uno en uno. La subida a Flutter 3.50.1 y un cambio del kit quedaron sujetos a un único conjunto de criterios de aceptación: pasa la puerta verde, la hoja del apodo se ve bien en claro y oscuro, una compilación sobrescribe el guardado de otra más antigua sin perder el progreso, y el paquete de lanzamiento de Android pasa una revisión de sus archivos de punto. Una lista, revisada una vez, antes de que cualquiera de los dos movimientos contara como hecho.

Partimos de dos estados conocidos y no de una corazonada. Una rama era la pareja más antigua: compilación 24 sobre el kit 0.5.0. La otra era la compilación que ya había pasado una ronda de TestFlight sobre un kit más nuevo, el que lleva iCloud y Game Center. Elegir entre ellas es la decisión real; los números de versión solo la describen.

## Qué atrapa de verdad la puerta

En una primera pasada validamos el candidato ejecutando el análisis de Dart y compilando para un simulador de iPhone de 375 puntos, donde guardamos un apodo y un registro uno a uno y los volvimos a leer. Ese es justo el tipo de comprobación que una subida de versión suele romper en silencio: no la compilación, sino las pequeñas cosas recordadas. La gracia de una única puerta es que el fallo se encuentra en un solo sitio, en un solo momento, en lugar de aparecer días después como un guardado que no carga.

Escribimos esto mientras la comprobación sigue en marcha, así que lo decimos con franqueza: los criterios están fijados, las primeras pasadas están en verde, y las dos últimas —el caso de sobrescribir el guardado y la revisión del paquete de Android— son las que quedan por confirmar antes de darlo por hecho. Preferimos publicar la puerta tal como está antes que anunciar una versión que aún no hemos terminado de demostrar.

## FAQ

### ¿Por qué subir Flutter y el kit a la vez?

Porque el riesgo está en lo que cambia por debajo, no en el número de versión. Una sola puerta de aceptación cubre los dos movimientos a la vez.

### ¿Qué revisa la puerta?

La puerta verde, la hoja del apodo en claro y oscuro, que un guardado antiguo sobreviva a una compilación nueva, y la revisión de archivos de punto del paquete de Android.
