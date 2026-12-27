---
title: A fila de aliados que quebrou no último mar
description: O ato 30 de Inkisle adiciona alianças. Quando os novos atos entraram na linha principal, uma pequena fila que lista seus aliados procurou o time do jogador do jeito errado e quebrou no primeiro quadro. Aqui está a correção de uma linha e por que ela passou por um portão de testes verde.
slug: the-ally-row-that-threw
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, aliança, erro, motor, testes
image_alt: Duas formas de ilha amistosas ligadas por uma breve linha contínua, com uma pequena marca de aviso acima.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

O ato 30 é onde Inkisle apresenta as alianças: quando dois lados são amigos, suas ilhas contam como um só lado, e uma fase pode ser vencida mantendo metade do tabuleiro. Levar os novos atos para a linha principal significou passar as alianças pelas partes do jogo que já existiam, e uma dessas partes quebrou. Inkisle está em desenvolvimento para iOS.

## O que quebrou

A tela de batalha guarda uma pequena fila que mostra quais lados são amigos. Para preencher a fila de um assento, ela procura o time daquele assento. Os assentos são numerados a partir de um, e o assento um é o jogador. A busca de qualquer outro assento percorre a lista de jogadores de computador, mas o assento um não tem um jogador de computador por trás, então perguntar do modo comum pelo time do assento um não achava nada e lançava um erro já no primeiro quadro em que um tabuleiro era desenhado. As fases do ato haviam sido construídas em sua própria ramificação, onde foram verificadas, mas a junção com a tela compartilhada expôs a lacuna.

## A correção

Uma linha. Agora, antes de procurar entre os jogadores de computador, o código verifica se o assento é o do jogador: se for, devolve o time do jogador diretamente, e só nos demais casos procura entre os jogadores de computador. A carta náutica e as regras de dois jogadores não são tocadas, e os atos antigos mantêm seu comportamento.

## Por que um portão verde não pegou

Esta é a parte honesta. A equipe tinha um portão de testes verde que passava na ramificação do próprio ato e de novo na linha mesclada, e mesmo assim o erro chegou à tela compartilhada. Os testes do portão para os novos atos acionavam o motor do jogo diretamente, pelas regras e pelos bots, mas não pelo desenho da tela onde a fila vive, então a linha que lançava o erro nunca foi executada por um teste. Também não adicionamos um teste de tela para ela nesta mudança; a correção veio de ler o código durante a mesclagem. Esse é um limite real do que o portão protege: cobre bem as regras e o equilíbrio, e menos as telas.

## O que não verificamos

A correção foi verificada porque a linha mesclada compila e seus testes de regras passam, não abrindo o ato 30 num celular. Também não adicionamos um teste que teria pegado a falha original, então a mesma classe de erro pode escapar de novo por um caminho de tela. Registramos isso aqui em vez de afirmar que o portão agora cobre isso.

## Perguntas frequentes

### O que causou a falha no ato 30 de Inkisle?

Uma fila na tela de batalha procurava o time do jogador do mesmo jeito que procurava o de um jogador de computador, e o jogador não tem um jogador de computador por trás, então ela falhou no primeiro quadro.

### Foi pego por um teste?

Não. As regras do ato foram testadas, mas a fila da tela onde a falha estava não era acionada por um teste, então um portão verde a deixou passar para a linha mesclada.
