---
title: Un espacio para los nombres de los mares
description: En los mapas estrechos, la ruta punteada se veía entre las letras de algunos nombres. Ahora la ruta deja un hueco que se ajusta al tamaño del título.
slug: making-room-for-sea-names
lang: es
translation_of: en
category: making-of
keywords: Inkisle, carta náutica, diseño de mapas, nombres de mares, renderizado
image_alt: Dos marcadores de islas unidos por una ruta punteada que se interrumpe alrededor de las líneas que representan el título de un mar.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

En la carta náutica de Inkisle, una ruta conecta los niveles. Cuando hay poco ancho, el camino que sale de un mar a veces pasa justo por detrás de su nombre. Las palabras ya se dibujaban encima de la ruta, pero los puntos seguían asomando entre las letras.

Estamos desarrollando Inkisle para iOS.

## Un hueco a la medida del título

La carta mide el título con el mismo estilo de texto, la misma escala y el mismo ancho disponible que usa al dibujarlo. Deja libre ese espacio en la capa de la ruta con un borde suave. Las islas y el agua se siguen viendo en el hueco, y la ruta continúa al otro lado.

## En busca de los píxeles que sobran

En una prueba de widgets, dibujamos la misma zona de la carta primero con una ruta continua y luego con una punteada. Comparamos los píxeles bajo el título por donde pasaría la ruta. La prueba cubre coreano e inglés en anchos de 320, 375 y 440 píxeles. Comprueba el dibujo en el entorno de prueba. La lectura de la carta con un móvil en la mano requiere una comprobación aparte.

## Preguntas frecuentes (FAQ)

### ¿Qué cambia en la carta náutica?

La ruta deja un hueco alrededor del título del mar. Las islas y el agua se siguen viendo en ese espacio.

### ¿Qué anchos comprobó la prueba de widgets?

Comprobó 320, 375 y 440 píxeles en coreano e inglés.
