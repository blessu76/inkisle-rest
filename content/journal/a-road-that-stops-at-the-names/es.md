---
title: Un camino que se detiene ante el nombre del mar
description: En la carta náutica de Inkisle, el camino que sale de un mar subía recto a través del propio título del mar. Hicimos que la línea de ruta se aparte con educación detrás del nombre y añadimos una prueba de píxeles que la protege.
slug: a-road-that-stops-at-the-names
lang: es
translation_of: en
category: making-of
keywords: Inkisle, carta náutica, ruta, orden de dibujo, contraste
image_alt: Una línea de ruta punteada que sube desde una isla hacia el título de un mar y se detiene justo antes de las letras.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

La carta náutica de Inkisle es un largo camino de fases agrupadas en mares. Cada mar tiene un título en su parte superior. Una línea de ruta sale de la isla más alta de un mar y sube recta, y en un teléfono estrecho esa línea pasaba justo por el nombre del mar. El nombre aún se leía —las letras se dibujaban encima—, pero la línea punteada que se veía por los huecos entre las letras parecía un error, y lo era. Inkisle está en desarrollo para iOS.

## Qué estaba mal en realidad

El título ya se dibujaba por encima de la ruta en el orden de capas, así que no era un caso de que el camino tapara el texto. El problema era que el título no tenía fondo: la mayoría de los encabezados de mar se apoyan en una pequeña placa de papel, pero los lisos no, así que el camino se veía por el espacio alrededor de cada letra. La ruta que sale de un mar sube desde la isla más alta de ese mar y cruza el encabezado, lo que ocurre en el ancho de un teléfono en mares concretos como el 22, el 2-3, el 5-4 y el 14-4.

## La solución

Medimos el lugar del título con la misma fuente, escala y márgenes laterales que usa el encabezado, dejando un pequeño relleno, y luego borramos la ruta dentro de ese lugar. Las islas no se tocan; solo la ruta se dibuja en su propia capa, y cada punto medido se recorta de esa capa con un borde suave y difuminado, así que la línea se desvanece justo antes de las letras en lugar de cortarse con una línea dura. Cuando una tarjeta de historia está abierta, el encabezado se oculta, así que entonces no hace falta recorte. Nada más del encabezado —sus colores, su placa en los mares de papel, su lugar— cambió.

## La prueba

Ahora una prueba comprueba esto directamente. Para un conjunto de mares y dos anchos, confirma que el título «completado» queda dentro del lugar recortado, y en los mares donde la ruta pasa bajo el título dibuja los mismos píxeles dos veces, con y sin el camino, y exige cero píxeles distintos bajo las letras. Antes de la corrección esa cuenta no era cero; después, lo es. El cambio se hizo sobre la línea principal actual, así que la corrección se apoya en el código más reciente.

## Lo que no hemos comprobado

La corrección se revisó con renders de prueba, donde la fuente es un marcador de bloques, en dos anchos y dos idiomas. En una pantalla ancha (un iPad en horizontal) la ruta pasa al lado del título; confirmamos que ese diseño sigue superando su propia prueba, pero no volvimos a capturarlo. En un ancho muy estrecho (320) un título en inglés que se parte en dos líneas aún puede tocar el borde de la isla superior; ese diseño es anterior a este cambio y queda fuera del alcance aquí. No lo hemos visto en un teléfono real.

## Preguntas frecuentes

### ¿Por qué una línea punteada cruzaba el nombre del mar en la carta de Inkisle?

La ruta que sale de un mar subía desde su isla más alta y cruzaba el encabezado, y los encabezados lisos no tenían fondo para ocultarlo. Ahora la línea se borra donde está el título.

### ¿Se movieron las islas?

No. Solo cambió el dibujo de la línea de ruta; las posiciones de las islas, los colores y el propio encabezado son iguales.
