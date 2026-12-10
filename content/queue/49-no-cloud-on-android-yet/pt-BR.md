---
title: Ainda sem nuvem no Android
description: No iOS, o Inkisle guarda o progresso no iCloud. No Android, o mesmo código recorre só ao aparelho, e a classificação fica escondida até o kit compartilhado ganhar um caminho para Android.
slug: no-cloud-on-android-yet
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, classificação
image_alt: Dois contornos de celular, um ligado a uma nuvem e outro sozinho, ao lado de uma moldura de placar vazia.
copy_review: quill 2026-12-11
---

O Inkisle guarda o progresso com um único trecho de código compartilhado. No iOS, esse trecho entrega ao jogo um armazenamento apoiado no iCloud, então o progresso, a escolha de idioma e apelido e o saldo de Ink grátis seguem a mesma conta Apple para outro aparelho. No Android, a mesma chamada devolve um armazenamento que guarda tudo no celular. Estamos desenvolvendo Inkisle para iOS e Android.

A classificação segue o mesmo padrão. O iOS envia as pontuações pelo Game Center. No Android, o código pede um destino de pontuações e recebe um que não faz nada, e o id do app do Play Games e os ids de placar continuam vazios, então a tela de classificação fica escondida em vez de mostrar um botão que não pode funcionar.

Este é um ponto de parada proposital, não um defeito a corrigir apenas no app. O Android poderá reutilizar as mesmas chaves de salvamento e as mesmas regras de mesclagem quando o kit compartilhado tiver um caminho para Android — uma opção que estamos avaliando é o Saved Games do Google Play Games, com o armazenamento do aparelho como reserva quando ninguém está conectado ou o celular está offline. Isso ainda está em avaliação, não decidido, e até lá o progresso do Android fica no aparelho.

## Perguntas frequentes

### O que seria preciso para o Android levar o progresso entre celulares?

O kit compartilhado precisaria de um caminho de nuvem para Android que mantenha as mesmas chaves de salvamento e regras de mesclagem; até lá o Android guarda o progresso só no aparelho.

### Por que falta a classificação no Android?

O id do app do Play Games e os ids de placar estão vazios, então o código esconde a entrada em vez de mostrar um botão morto.
