---
title: Un botón de saltar que desapareció
description: En el cielo claro de día de la intro, el botón de saltar de Inkisle se volvió oscuro y desapareció tras las líneas de velocidad. Le dimos colores fijos de texto claro sobre fondo oscuro y una prueba en cinco momentos del día.
slug: a-skip-button-that-vanished
lang: es
translation_of: en
category: making-of
keywords: Inkisle, intro, botón de saltar, contraste, interfaz
image_alt: Un marco de teléfono con un cielo diurno claro, líneas de velocidad cruzándolo y un botón pequeño y nítido en la esquina inferior que sigue legible sobre ellas.
copy_review: quill 2026-12-11
---

La intro de Inkisle muestra un cielo breve al abrir, y un botón de saltar aparece en una esquina al poco tiempo. El botón tomaba su texto y su fondo de la misma paleta de cielo que usaba la intro — el color de título de la paleta para la etiqueta y ese mismo color con baja opacidad para el fondo. Estamos desarrollando Inkisle para iOS.

Eso funcionaba en la mayoría de los cielos. Pero en la paleta clara de día el color de título es oscuro, así que el botón quedó como texto oscuro sobre una placa casi transparente. Las líneas de velocidad de la intro pasaban justo por allí, y la etiqueta se hundió en ellas. El botón seguía ahí y seguía siendo pulsable; simplemente había dejado de verse.

El arreglo hace que el botón no siga la paleta en absoluto. Su etiqueta ahora es blanco fijo a 15 puntos y peso alto con sombra, su placa es negro al 70 por ciento, y conserva un borde blanco fino. El área pulsable es de al menos 88 por 48 píxeles lógicos, queda en lo más alto de la pila y se mantiene dentro del área segura en la esquina inferior con un pequeño margen. Nada de eso cambia con la hora del día.

Ahora una prueba de widget revisa el botón en cinco momentos del día — amanecer, mañana, día, atardecer y noche. Para cada uno comprueba que la etiqueta es clara sobre oscuro, que el borde y el tamaño son correctos, que el botón es la capa superior y que permanece en pantalla. La prueba fallaba con el antiguo código de la paleta de día y ahora pasa.

## Preguntas frecuentes

### ¿Por qué desapareció el botón de saltar de la intro?

Usaba el color de título de la paleta de cielo, que es oscuro en el cielo claro de día, así que la etiqueta se hundió en el fondo y en las líneas de velocidad detrás.

### ¿El arreglo depende de la hora del día?

No. El botón usa ahora colores fijos de texto claro sobre fondo oscuro, así que se ve igual a cualquier hora del día.
