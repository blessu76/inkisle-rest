---
title: Uma rota que para no título
description: Na carta náutica, uma linha de rota atravessava o título do mar. Encurtamos para que a linha se rompa logo antes das palavras.
slug: a-route-that-stops-at-the-title
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, carta náutica, desenho, interface
image_alt: Uma linha de rota pontilhada que sobe de uma ilha e para logo antes de um título, e reaparece acima dele.
copy_review: quill 2026-12-08
---

Na carta de Inkisle, cada mar tem um título no topo, e uma linha de rota pontilhada sai do mar em direção ao próximo. Em alguns mares a rota subia reta através do título, então os pontos cruzavam as palavras. Desenhávamos o título acima da linha, mas o título não tinha fundo, então a linha continuava aparecendo entre as letras. Estamos desenvolvendo Inkisle para iOS.

A correção mede o título com o mesmo estilo de texto, escala e largura que a carta usa, depois desenha a rota numa camada separada e recorta exatamente essa forma com uma borda suave. As ilhas ficam intactas, e a rota agora se rompe logo antes do título e continua acima dele. Quando o cartão de história de um mar está aberto e o título está oculto, o recorte também não é desenhado.

Um teste desenha cada mar em larguras de telefone de 320, 375 e 440 pixels lógicos, em coreano e inglês. Onde uma rota passa sob um título, ele desenha o mesmo ponto duas vezes — uma com a rota oculta e outra com a rota visível — e os pixels sob o título precisam coincidir. O teste falhava no código antigo e agora passa, e oito testes de carta relacionados continuam passando.

## Perguntas frequentes

### Por que a rota cruzava o título?

O título era desenhado acima da linha, mas não tinha fundo, então os pontos apareciam entre as letras.

### Como isso foi corrigido agora?

A rota é desenhada em sua própria camada e a forma do título é recortada dela com uma borda suave.
