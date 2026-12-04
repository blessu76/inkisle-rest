---
title: Quando o tabuleiro chega à borda esquerda
description: O tabuleiro de batalha de Inkisle vai até a borda da tela. Testamos o que acontece quando o dedo começa a arrastar por ali.
slug: when-the-board-meets-the-left-edge
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, tabuleiro de batalha, gesto na borda, controles por toque
image_alt: Uma seta coral sai da borda esquerda do contorno de um celular e aponta para uma caixa de seleção pontilhada sobre o mar.
copy_review: iris 2026-11-30
published: 2026-12-04T17:35+09:00
---

Ao iniciar um arraste pela borda esquerda de uma batalha de Inkisle, o tabuleiro precisa receber o movimento. Nos layouts de celular que testamos, a borda faz parte da área de jogo. Se o gesto começar em mar aberto, dá para desenhar uma caixa de seleção em volta das ilhas. Estamos desenvolvendo Inkisle para iOS.

Nos testes de interface, entramos em batalha pela carta náutica com a tela na vertical, usando larguras de 375 e 320 pixels lógicos. Começamos a arrastar na parte de cima, no meio e na parte de baixo da borda esquerda do tabuleiro. O tabuleiro recebeu o movimento e a batalha continuou aberta depois que soltamos o dedo. Em outro teste, a 375 pixels lógicos, conferimos se arrastar no mar aberto desenhava uma caixa de seleção.

Também conferimos se a batalha se fechava quando o teste enviava ao aplicativo uma solicitação para voltar. Os gestos foram testados com toques simulados. Ainda precisamos verificar como a borda responde em um iPhone.

## FAQ

### O que acontece se eu começar a arrastar em mar aberto na borda esquerda?

No teste com largura de 375 pixels lógicos, o tabuleiro desenhou uma caixa de seleção e a batalha continuou aberta.

### Quais larguras de tela foram usadas nos testes?

Usamos layouts na vertical com larguras de 375 e 320 pixels lógicos.
