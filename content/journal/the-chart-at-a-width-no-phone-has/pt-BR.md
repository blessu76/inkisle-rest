---
title: A carta numa largura que nenhum celular tem
description: Inkisle não tem versão web nem modo paisagem, então para conferir como sua carta se comporta numa tela muito larga nós a desenhamos dentro de um teste a 1280 pixels e lemos os números. Nenhum código mudou; um teste foi adicionado.
slug: the-chart-at-a-width-no-phone-has
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, carta náutica, layout, testes, telas largas
image_alt: Uma carta larga com uma única fileira de formas de ilha espalhada, e uma linha de margem tracejada de cada lado.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

A carta náutica de Inkisle é feita para um celular segurado na vertical com uma mão, e essa é a única forma em que o app sai: não há versão web nem modo paisagem. Então, quando surgiu uma pergunta sobre como a carta ficaria numa tela muito larga, as ferramentas de sempre não serviam — não havia janela para abri-la. Respondemos desenhando a carta dentro de um teste com largura de 1280 pixels e lendo os números. Inkisle está em desenvolvimento para iOS.

## Por que um teste

Um teste pode dispor uma tela em qualquer tamanho, até um que nenhum aparelho compatível tem. Colocamos a carta em 1280 por 900 pixels lógicos, carregamos um save com os catorze mares concluídos e usamos uma fonte arredondada e em negrito para os rótulos. Essa largura é mais larga que qualquer celular e que um tablet segurado do jeito habitual, então ela força o layout mais do que um aparelho real. O mesmo teste também roda a carta a 768 pixels, para que ambos sejam verificados lado a lado.

## O que vimos

Duas coisas, ambas sobre o caso largo.

- **Os nós ficam dentro.** A carta dispõe suas fases em fileiras com um vão vertical fixo, então espalhá-las de lado não as faz sobrepor nem cortar. Uma verificação numérica confirma que o centro de cada nó, mais sua área de toque, fica dentro das bordas esquerda e direita tanto a 1280 quanto a 768.
- **Os nós se espalham, não colidem.** Como o espaçamento entre fileiras não muda, uma tela larga só dá ao mesmo layout mais espaço nas laterais. Nada na captura larga se sobrepôs ou foi cortado.

## O que adicionamos

Um pequeno arquivo de teste com três verificações — as duas verificações numéricas de limite acima e uma renderização da carta inteira a 1280, que garante que cada nó é desenhado em alguma cor não branca e que nada lançou erro. Não há comparação visual com uma imagem guardada, porque um único conjunto de números basta para um layout sem arte fixa. Nenhum código do jogo mudou por isso, então a mudança é só um teste.

## O que não verificamos

A fonte do teste é um bloco, então rótulos em coreano e outros não latinos aparecem como formas preenchidas na captura; números e letras latinas são a fonte real. A renderização é um teste, não uma janela real, e não abrimos a carta num tablet ou celular de verdade nessa largura. E essas verificações não entram no portão diário — no ambiente de teste os casos mais pesados só rodam quando pedidos, então uma regressão num layout muito largo ainda poderia escapar a menos que alguém as rode.

## Perguntas frequentes

### A carta do Inkisle funciona numa tela larga?

Num teste, seu layout se espalha para os lados e fica dentro das bordas numa tela muito larga, mas o Inkisle sai para celulares na vertical, sem modo paisagem nem versão web.

### Isso mudou algum código do jogo?

Não. Adicionou um teste que desenha a carta a 1280 e 768 pixels; o jogo em si não foi tocado.
