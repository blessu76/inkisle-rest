---
title: Quando um arquivo temporário de som desaparece
description: Inkisle agora verifica os arquivos temporários de som antes de tocar o áudio e recria um arquivo ausente quando precisa dele.
slug: when-a-temporary-sound-file-disappears
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, áudio de jogo, efeitos sonoros, som ambiente do mar, arquivos temporários
image_alt: Uma seta liga o contorno pontilhado de um arquivo a um ícone de arquivo em traço contínuo com uma onda dentro.
copy_review: iris 2026-11-29
published: 2026-11-30T17:15+09:00
---

Inkisle reproduz efeitos sonoros e o som ambiente do mar a partir de arquivos WAV temporários. Antes, o jogo guardava o local onde tinha gravado o arquivo e reutilizava o caminho. Se o arquivo sumisse com o jogo em execução, o caminho salvo continuava apontando para o mesmo lugar, mas a próxima reprodução podia falhar.

Estamos desenvolvendo Inkisle para iOS.

## Procurar o arquivo antes de tocar

Antes de reutilizar um caminho, o jogo agora verifica se o arquivo ainda está lá. Se tiver sumido, o jogo grava o arquivo de novo. O som do mar passa pela mesma verificação no início de cada repetição. Quando chegam dois pedidos pelo mesmo efeito logo após o arquivo sumir, uma única gravação atende aos dois pedidos simultâneos.

## Apagar um arquivo de propósito

Nos testes, apagamos um arquivo de efeito e verificamos se o pedido seguinte o recriava e o enviava a um reprodutor de teste. Também apagamos o arquivo de som do mar entre duas repetições e conferimos a seguinte. Os testes cobrem a recuperação dos arquivos e os pedidos enviados ao reprodutor. A frequência com que isso acontece no celular e o som da retomada ainda precisam ser verificados em um aparelho.

## Perguntas frequentes (FAQ)

### Quando o jogo recria um arquivo de som ausente?

O jogo grava o arquivo de novo quando um efeito ou uma nova repetição do som do mar precisa dele.

### O que os testes verificaram?

Verificaram se o arquivo era recriado e se o pedido seguinte chegava ao reprodutor de teste.
