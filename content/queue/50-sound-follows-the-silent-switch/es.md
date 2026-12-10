---
title: Un sonido que sigue el interruptor de silencio
description: Recorrimos de punta a punta el camino del sonido y la vibración de Inkisle y no hallamos ningún fallo. En el iPhone el sonido sigue el interruptor de silencio a propósito, y la vibración no tiene ajuste propio.
slug: sound-follows-the-silent-switch
lang: es
translation_of: en
category: making-of
keywords: Inkisle, sonido, vibración, interruptor de silencio
image_alt: Un teléfono con el interruptor de silencio activado, un pequeño altavoz tachado al lado y una marca suave de vibración.
copy_review: quill 2026-12-08
---

Un jugador nos dijo que faltaban el sonido y la vibración aunque ambos estuvieran activados. Antes de cambiar nada, recorrimos todo el camino en Inkisle —desde el interruptor de ajustes, pasando por el valor guardado, hasta donde suena un efecto y donde se dispara la vibración— y el camino estaba intacto de principio a fin. No encontramos ningún fallo que corregir en el código. Estamos desarrollando Inkisle para iOS.

En el iPhone el sonido usa la categoría de audio ambient, que sigue el interruptor de silencio a propósito: con el teléfono en silencio, los efectos se quedan callados. Esa es la respuesta más probable a «active el sonido y no oí nada», y es una decisión de producto, no un defecto. La vibración es un solo toque medio al capturar una isla, siempre activa, sin ajuste propio.

Sí cerramos una laguna: la línea que dispara la vibración de captura no tenía prueba, así que una edición futura podría romper la conexión sin avisar. Ahora la tiene. Si la vibración merece su propio interruptor, y si el sonido debería ignorar el interruptor de silencio, son decisiones que dejamos abiertas — ambas cambiarían el texto de la pantalla de ajustes, así que van juntas.

## Preguntas frecuentes

### ¿Por qué no hay sonido con el teléfono en silencio?

Los efectos usan la categoría de audio ambient, que sigue el interruptor de silencio a propósito.

### ¿Hay un ajuste para la vibración?

No. Es un solo toque medio al capturar, siempre activo, sin ajuste propio.
