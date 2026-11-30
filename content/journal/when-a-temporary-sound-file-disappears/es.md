---
title: Cuando desaparece un archivo temporal de sonido
description: Inkisle comprueba los archivos de sonido temporales antes de reproducirlos y vuelve a crear los que faltan cuando los necesita.
slug: when-a-temporary-sound-file-disappears
lang: es
translation_of: en
category: making-of
keywords: Inkisle, audio de videojuegos, efectos sonoros, ambiente marino, archivos temporales
image_alt: Una flecha une el contorno punteado de un archivo con un icono de archivo de línea continua que contiene una onda.
copy_review: iris 2026-11-29
published: 2026-11-30T17:15+09:00
---

Inkisle reproduce los efectos sonoros y el ambiente marino desde archivos WAV temporales. Antes, el juego recordaba dónde había escrito un archivo y volvía a usar esa ruta. Si el archivo desaparecía con el juego en marcha, la ruta guardada seguía apuntando al mismo sitio, pero la siguiente reproducción podía fallar.

Estamos desarrollando Inkisle para iOS.

## Buscar el archivo antes de reproducir

Antes de volver a usar una ruta, el juego comprueba ahora que el archivo sigue ahí. Si falta, lo escribe de nuevo. El sonido del mar pasa por la misma comprobación al comenzar cada repetición del bucle. Si llegan a la vez dos solicitudes del mismo efecto después de que desaparezca el archivo, se vuelve a escribir una sola vez.

## Borrar un archivo a propósito

En las pruebas, borramos un archivo de efecto y comprobamos que la siguiente solicitud lo recreaba y lo pasaba a un reproductor de pruebas. También borramos el archivo de ambiente marino entre dos repeticiones y comprobamos la siguiente. Las pruebas cubren la recuperación del archivo y las solicitudes que recibe el reproductor. Queda por comprobar en un teléfono con qué frecuencia ocurre y cómo se oye la recuperación.

## Preguntas frecuentes (FAQ)

### ¿Cuándo vuelve el juego a escribir un archivo de sonido que falta?

Lo escribe de nuevo cuando un efecto o una nueva repetición del ambiente marino necesita ese archivo.

### ¿Qué comprobaron las pruebas?

Comprobaron que el archivo volvía a crearse y que la siguiente solicitud llegaba al reproductor de pruebas.
