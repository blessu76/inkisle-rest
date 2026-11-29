---
title: Espaço para os nomes dos mares
description: Nos mapas estreitos, a rota pontilhada aparecia entre as letras de alguns nomes. Agora a rota deixa um espaço que acompanha o tamanho do título.
slug: making-room-for-sea-names
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, carta náutica, design de mapas, nomes dos mares, renderização
image_alt: Dois marcadores de ilha ligados por uma rota pontilhada que faz uma pausa ao redor dos traços que representam o título de um mar.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

Na carta náutica de Inkisle, uma rota liga as fases. Quando a tela é mais estreita, o caminho que sai de um mar às vezes passa bem atrás do nome dele. O texto já era desenhado por cima da rota, mas os pontos ainda apareciam entre as letras.

Estamos desenvolvendo Inkisle para iOS.

## Um espaço do tamanho do título

A carta mede o título com o mesmo estilo de texto, a mesma escala e a mesma largura disponível que usa para desenhá-lo. Esse espaço fica livre na camada da rota, com uma borda suave. As ilhas e a água continuam visíveis ali, e a rota segue do outro lado do título.

## Em busca dos pixels que sobraram

Em um teste de widgets, desenhamos o mesmo trecho da carta primeiro com uma linha contínua e depois com uma pontilhada. Comparamos os pixels sob o título, por onde passaria a rota. O teste abrange coreano e inglês nas larguras de 320, 375 e 440 pixels. Ele verifica o desenho no layout de teste. Ler a carta no celular em mãos exige uma verificação separada.

## Perguntas frequentes (FAQ)

### O que muda na carta náutica?

A rota deixa um espaço ao redor do título do mar. As ilhas e a água continuam visíveis ali.

### Quais larguras o teste de widgets verificou?

Verificou 320, 375 e 440 pixels em coreano e inglês.
