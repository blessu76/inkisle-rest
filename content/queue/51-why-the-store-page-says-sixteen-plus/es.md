---
title: Por qué la ficha de la tienda dice «16 años o más»
description: Fijamos el aviso de edad de Inkisle en 16 años o más y anotamos, según el código, qué datos recoge la app y cuáles no. No hay servidor propio, ni analíticas, ni SDK de anuncios; el único campo de texto libre es el apodo.
slug: why-the-store-page-says-sixteen-plus
lang: es
translation_of: en
category: making-of
keywords: Inkisle, clasificación por edad, privacidad, recogida de datos
image_alt: Una hoja de papel con una gran marca 16+ y, al lado, tres bandejas pequeñas y vacías rotuladas cuenta, analíticas y anuncios.
copy_review: quill 2026-12-11
---

Inkisle es un juego tranquilo sobre islas y tinta, pero lo tranquilo no decide el aviso de edad. La ficha de una tienda tiene que responder para quién es el juego, y esa respuesta debe resistir a la vez las normas de privacidad infantil de varios países. Fijamos el aviso en 16 años o más y quitamos todo lo que apuntaba en sentido contrario. Estamos desarrollando Inkisle para iOS. Todavía no hay ninguna ficha publicada en la tienda.

En el código había poco que quitar. Los doce idiomas de la app nunca usaron las palabras niños, infantil o familia, así que no hubo que reescribir ninguna pantalla: solo añadimos una línea que indica la edad, en todos los idiomas. El texto de la tienda era lo contrario: tenía una línea inclinada hacia una categoría infantil, y la cambiamos para decir con claridad que el juego no es para niños y no elige una categoría infantil.

## Qué recoge la app y qué no

Anotamos las respuestas mirando el código y no la memoria, porque el formulario de la tienda las pide como sí o no. Nada llega a un servidor nuestro. En la app no hay cuenta, ni inicio de sesión, ni SDK de analíticas, ni SDK de anuncios, ni SDK de fallos. Los identificadores que buscaría un rastreador —el de publicidad y los distintos identificadores del dispositivo— no se leen siquiera.

Lo que sí existe es poco. El apodo que escribes para la clasificación es texto libre de dos a doce caracteres, y se guarda en el dispositivo y, si iCloud está activo, en tu propio almacén privado de iCloud, no en el nuestro. En iOS la clasificación solo envía la puntuación a Game Center; el apodo nunca viaja con ella. Los pagos, cuando lleguen, los gestiona la propia tienda.

## La etiqueta que viene después

Apple y Google preguntan ambos en un formulario «qué datos recoges», y nuestra respuesta honesta es: casi ninguno. Anotarlo es lo importante: una lista corta que podemos defender vale más que un párrafo que no. Puede que más adelante hagan falta dos pasos de edad: el apodo de texto libre y los comentarios, si el sitio web llega a activarlos. Los anotamos y no los construimos. También dejamos una pregunta abierta por escrito: cómo debe responderse en las etiquetas de privacidad la sincronización del apodo por iCloud y la puntuación de Game Center aún no está del todo resuelto, y hay que contrastarlo con las consolas de las tiendas antes de enviar nada.

## FAQ

### ¿Inkisle recoge mis datos?

Ningún dato va a un servidor nuestro. No hay cuenta, analíticas ni SDK de anuncios; el apodo se queda en tu dispositivo o en tu propio iCloud.

### ¿Por qué 16 años o más?

Fijamos un único límite de edad para todo el estudio y lo escribimos en la app y en el texto de la tienda, así que ninguna pantalla sugiere que el juego sea para niños.
