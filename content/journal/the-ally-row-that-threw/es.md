---
title: La fila de aliados que falló en el último mar
description: El acto 30 de Inkisle añade alianzas. Cuando los nuevos actos se unieron a la línea principal, una pequeña fila que lista a tus aliados buscó el bando del jugador de forma equivocada y falló en el primer fotograma. Aquí está la corrección de una línea y por qué sobrevivió a una puerta de pruebas en verde.
slug: the-ally-row-that-threw
lang: es
translation_of: en
category: making-of
keywords: Inkisle, alianza, error, motor, pruebas
image_alt: Dos formas de isla amistosas unidas por una breve línea continua, con una pequeña marca de aviso encima.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

El acto 30 es donde Inkisle presenta las alianzas: cuando dos bandos son amigos, sus islas cuentan como uno solo, y una fase puede ganarse manteniendo la mitad del tablero. Llevar los nuevos actos a la línea principal significó enhebrar las alianzas por las partes del juego que ya existían, y una de esas partes se rompió. Inkisle está en desarrollo para iOS.

## Qué se rompió

La pantalla de batalla guarda una pequeña fila que muestra qué bandos son amigos. Para llenar la fila de un asiento, busca el equipo de ese asiento. Los asientos se numeran desde uno, y el asiento uno es el jugador. La búsqueda de cualquier otro asiento recorre la lista de jugadores de computadora, pero el asiento uno no tiene un jugador de computadora detrás, así que preguntar del modo habitual por el equipo del asiento uno no encontraba nada y lanzaba un error en el primer fotograma en que se dibujaba un tablero. Las fases del acto se habían construido en su propia rama, donde fueron comprobadas, pero la unión con la pantalla compartida expuso el hueco.

## La corrección

Una línea. Ahora, antes de buscar entre los jugadores de computadora, el código comprueba si el asiento es el del jugador: si lo es, devuelve el equipo del jugador directamente, y solo en caso contrario busca entre los jugadores de computadora. La carta náutica y las reglas de dos jugadores no se tocan, y los actos antiguos conservan su comportamiento.

## Por qué una puerta en verde no lo atrapó

Esta es la parte honesta. El equipo tenía una puerta de pruebas en verde que pasaba en la rama del propio acto y otra vez en la línea fusionada, y aun así el error llegó a la pantalla compartida. Las pruebas de la puerta para los nuevos actos accionaban el motor del juego directamente, a través de las reglas y los bots, pero no a través del dibujo de la pantalla donde vive la fila, así que la línea que fallaba nunca fue ejecutada por una prueba. En este cambio tampoco añadimos una prueba de pantalla para ella; la corrección salió de leer el código durante la fusión. Ese es un límite real de lo que la puerta protege: cubre bien las reglas y el balance, y las pantallas menos.

## Lo que no hemos comprobado

La corrección se verificó porque la línea fusionada compila y sus pruebas de reglas pasan, no abriendo el acto 30 en un teléfono. Tampoco hemos añadido una prueba que habría atrapado el fallo original, así que la misma clase de error podría colarse otra vez por una ruta de pantalla. Lo anotamos aquí en lugar de afirmar que la puerta ahora lo cubre.

## Preguntas frecuentes

### ¿Qué causó el fallo en el acto 30 de Inkisle?

Una fila de la pantalla de batalla buscaba el equipo del jugador del mismo modo en que buscaba el de un jugador de computadora, y el jugador no tiene un jugador de computadora detrás, así que falló en el primer fotograma.

### ¿Lo atrapó una prueba?

No. Las reglas del acto sí se probaron, pero la fila de la pantalla donde vivía el fallo no la accionaba una prueba, así que una puerta en verde lo dejó pasar a la línea fusionada.
