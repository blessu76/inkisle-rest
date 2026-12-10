---
title: Una ruta que se detiene en el título
description: En la carta marina, una línea de ruta cruzaba el título del mar. La cortamos para que se rompa justo antes de las palabras.
slug: a-route-that-stops-at-the-title
lang: es
translation_of: en
category: making-of
keywords: Inkisle, carta marina, dibujo, interfaz
image_alt: Una línea de ruta punteada que sube desde una isla y se detiene justo antes de un título, y reaparece por encima.
copy_review: quill 2026-12-08
---

En la carta de Inkisle, cada mar tiene un título arriba, y una línea de ruta punteada sale del mar hacia el siguiente. En algunos mares la ruta subía recta a través del título, así que los puntos cruzaban las palabras. Dibujábamos el título por encima de la línea, pero el título no tenía fondo, así que la línea seguía viéndose entre las letras. Estamos desarrollando Inkisle para iOS.

El arreglo mide el título con el mismo estilo de texto, escala y ancho que usa la carta, luego dibuja la ruta en una capa aparte y recorta exactamente esa forma con un borde suave. Las islas quedan intactas, y la ruta ahora se rompe justo antes del título y continúa por encima. Cuando la tarjeta de historia de un mar está abierta y el título se oculta, el recorte tampoco se dibuja.

Una prueba dibuja cada mar en anchos de teléfono de 320, 375 y 440 píxeles lógicos, en coreano e inglés. Donde una ruta pasa bajo un título, dibuja el mismo punto dos veces —una con la ruta oculta y otra con la ruta visible— y los píxeles bajo el título deben coincidir. La prueba fallaba con el código antiguo y ahora pasa, y ocho pruebas de carta relacionadas siguen pasando.

## Preguntas frecuentes

### ¿Por qué la ruta cruzaba el título?

El título se dibujaba por encima de la línea pero no tenía fondo, así que los puntos se veían entre las letras.

### ¿Cómo se arregló ahora?

La ruta se dibuja en su propia capa y la forma del título se recorta de ella con un borde suave.
