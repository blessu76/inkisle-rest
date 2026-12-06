---
title: La batalla espera mientras apuntas
description: Al abrir el puerto o elegir un objetivo en Inkisle, la batalla se pausa. El anillo de puntería puede seguir moviéndose.
slug: the-battle-waits-while-you-aim
lang: es
translation_of: en
category: making-of
keywords: Inkisle, tablero de batalla, puerto, puntería, pausa
image_alt: Un panel del puerto cubre un tablero marino y, en el otro, un anillo coral rodea una isla.
copy_review: iris 2026-11-30
published: 2026-12-06T12:07+09:00
---

Puedes abrir el puerto en mitad de una batalla de Inkisle. Mientras está abierto, la batalla deja de avanzar. Cuando lo cierras, la batalla continúa. Estamos desarrollando Inkisle para iOS.

Al pasar del puerto a la selección de un objetivo, vuelves al tablero y aparece un anillo de puntería. El anillo puede latir mientras decides dónde apuntar. La batalla queda en pausa durante la elección y se reanuda si cancelas.

En las pruebas de interfaz comprobamos que la batalla se detiene al abrir el puerto, sigue en pausa mientras se anima el anillo y se reanuda al cerrar el puerto o cancelar la puntería. Probamos los botones habituales de pausa y reanudación por separado en un simulador de iOS. Falta comprobar el puerto y la puntería en un iPhone.

## FAQ

### ¿Avanza la batalla mientras elijo un objetivo?

La batalla sigue en pausa mientras se anima el anillo de puntería.

### ¿Qué pasa si cancelo la puntería?

Los controles de puntería se cierran y la batalla se reanuda.
