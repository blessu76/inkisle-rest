---
title: La carta en un ancho que ningún teléfono tiene
description: Inkisle no tiene versión web ni modo horizontal, así que para comprobar cómo se comporta su carta en una pantalla muy ancha la dibujamos dentro de una prueba a 1280 píxeles y leímos los números. No cambió el código; se añadió una prueba.
slug: the-chart-at-a-width-no-phone-has
lang: es
translation_of: en
category: making-of
keywords: Inkisle, carta náutica, diseño, pruebas, pantallas anchas
image_alt: Una carta ancha con una sola fila de formas de isla extendida, y una línea de margen discontinua a cada lado.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

La carta náutica de Inkisle está hecha para un teléfono sostenido en vertical con una mano, y esa es la única forma en que la app sale: no hay versión web ni modo horizontal. Así que cuando surgió una pregunta sobre cómo se vería la carta en una pantalla muy ancha, las herramientas de siempre no servían: no había ventana donde abrirla. Lo respondimos dibujando la carta dentro de una prueba a un ancho de 1280 píxeles y leyendo los números. Inkisle está en desarrollo para iOS.

## Por qué una prueba

Una prueba puede maquetar una pantalla a cualquier tamaño, incluso uno que ningún dispositivo compatible tiene. Pusimos la carta a 1280 por 900 píxeles lógicos, cargamos una partida con los catorce mares superados y usamos una fuente redondeada y en negrita para las etiquetas. Ese ancho es más ancho que cualquier teléfono y que una tableta sostenida del modo habitual, así que somete el diseño a más presión que un dispositivo real. La misma prueba ejecuta la carta también a 768 píxeles, de modo que ambos se revisan en paralelo.

## Qué vimos

Dos cosas, ambas sobre el caso ancho.

- **Los nodos se quedan dentro.** La carta coloca sus fases en filas con un hueco vertical fijo, así que extenderlas en horizontal no las hace solaparse ni recortarse. Una comprobación numérica confirma que el centro de cada nodo, más su zona de toque, se mantiene dentro de los bordes izquierdo y derecho tanto a 1280 como a 768.
- **Los nodos se separan, no chocan.** Como el espacio entre filas no cambia, una pantalla ancha solo da al mismo diseño más hueco a los lados. Nada en la captura ancha se solapó ni quedó cortado.

## Qué añadimos

Un pequeño archivo de prueba con tres comprobaciones: las dos comprobaciones numéricas de límites de arriba y una representación de la carta completa a 1280, que asegura que cada nodo se dibuja en algún color no blanco y que nada lanzó un error. No hay comparación visual con una imagen guardada, porque un solo conjunto de números basta para un diseño que no tiene ilustración fija. No cambió código del juego para esto, así que el cambio es solo una prueba.

## Lo que no hemos comprobado

La fuente de la prueba es un bloque, así que las etiquetas en coreano y otras no latinas aparecen como formas rellenas en la captura; los números y las letras latinas son la fuente real. La representación es una prueba, no una ventana real, y no hemos abierto la carta en una tableta o teléfono reales con este ancho. Y estas comprobaciones no se añaden a la puerta diaria: en el entorno de prueba los casos más pesados solo corren cuando se piden, así que una regresión en un diseño muy ancho aún podría colarse a menos que alguien las ejecute.

## Preguntas frecuentes

### ¿Funciona la carta de Inkisle en una pantalla ancha?

En una prueba, su diseño se extiende hacia los lados y se mantiene dentro de los bordes en una pantalla muy ancha, pero Inkisle sale para teléfonos en vertical, sin modo horizontal ni versión web.

### ¿Cambió esto algún código del juego?

No. Añadió una prueba que dibuja la carta a 1280 y 768 píxeles; el juego en sí no se tocó.
