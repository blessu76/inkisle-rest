---
title: Cuando el tablero llega al borde izquierdo
description: El tablero de batalla de Inkisle llega hasta el borde de la pantalla. Comprobamos qué ocurre al empezar a arrastrar desde ahí.
slug: when-the-board-meets-the-left-edge
lang: es
translation_of: en
category: making-of
keywords: Inkisle, tablero de batalla, gesto desde el borde, controles táctiles
image_alt: Una flecha de color coral parte del borde izquierdo del contorno de un móvil y apunta a un recuadro de selección punteado sobre el mar.
copy_review: iris 2026-11-30
published: 2026-12-04T17:35+09:00
---

Al iniciar un arrastre desde el borde izquierdo durante una batalla de Inkisle, el tablero debe recibir ese movimiento. En los diseños para móvil que probamos, el borde forma parte de la zona de juego. Si empiezas en mar abierto, puedes dibujar un recuadro para seleccionar islas. Estamos desarrollando Inkisle para iOS.

En las pruebas de interfaz entramos en batalla desde la carta náutica con la pantalla en vertical, a 375 y 320 píxeles lógicos de ancho. Iniciamos arrastres en la parte alta, central y baja del borde izquierdo del tablero. El tablero recibió el movimiento y la batalla siguió abierta al soltar el dedo. En otra prueba a 375 píxeles lógicos comprobamos que arrastrar desde mar abierto dibujaba un recuadro de selección.

También comprobamos que la batalla se cierra cuando la prueba envía a la aplicación una solicitud para volver atrás. Para los gestos usamos toques simulados. Falta comprobar cómo responde el borde en un iPhone.

## FAQ

### ¿Qué pasa si empiezo a arrastrar en mar abierto desde el borde izquierdo?

En la prueba a 375 píxeles lógicos, el tablero dibujó un recuadro de selección y la batalla siguió abierta.

### ¿Qué anchos de pantalla se usaron en las pruebas?

Probamos diseños en vertical de 375 y 320 píxeles lógicos de ancho.
