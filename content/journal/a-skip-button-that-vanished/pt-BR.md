---
title: Um botão de pular que sumiu
description: No céu claro de dia da intro, o botão de pular do Inkisle ficou escuro e sumiu atrás das linhas de velocidade. Demos a ele cores fixas de claro sobre escuro e um teste em cinco momentos do dia.
slug: a-skip-button-that-vanished
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, intro, botão de pular, contraste, interface
image_alt: Uma moldura de celular com um céu diurno claro, linhas de velocidade cruzando e um botão pequeno e nítido no canto inferior que continua legível sobre elas.
copy_review: iris 2026-12-24
published: 2026-12-30T15:41+09:00
---

A intro do Inkisle mostra um céu curto ao abrir, e um botão de pular aparece num canto logo em seguida. O botão tirava seu texto e seu fundo da mesma paleta de céu que a intro usava — a cor de título da paleta para o rótulo e essa mesma cor com baixa opacidade para o fundo. Estamos desenvolvendo Inkisle para iOS.

Isso funcionava na maioria dos céus. Mas na paleta clara de dia a cor de título é escura, então o botão virou texto escuro sobre uma placa quase transparente. As linhas de velocidade da intro passavam bem ali, e o rótulo afundou nelas. O botão ainda estava lá e ainda dava para tocar; ele apenas deixou de ser visível.

A correção impede o botão de seguir a paleta de todo. Seu rótulo agora é branco fixo a 15 pontos e peso forte com sombra, sua placa é preto a 70 por cento, e ele mantém uma borda branca fina. A área de toque é de pelo menos 88 por 48 pixels lógicos, ele fica no topo da pilha e permanece dentro da área segura no canto inferior com uma pequena margem. Nada disso muda com a hora do dia.

Um teste de widget agora verifica o botão em cinco momentos do dia — amanhecer, manhã, dia, crepúsculo e noite. Para cada um ele afere que o rótulo é claro sobre escuro, que a borda e o tamanho estão certos, que o botão é a camada mais alta e que permanece na tela. Adicionamos o teste junto com a correção.

## Perguntas frequentes

### Por que o botão de pular da intro sumiu?

Ele usava a cor de título da paleta de céu, que é escura no céu claro de dia, então o rótulo afundou no fundo e nas linhas de velocidade atrás.

### A correção depende da hora do dia?

Não. O botão agora usa cores fixas de claro sobre escuro, então fica igual em qualquer hora do dia.
