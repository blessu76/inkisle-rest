---
title: Por que a página da loja diz «16 anos ou mais»
description: Definimos o aviso de idade do Inkisle em 16 anos ou mais e anotamos, com base no código, o que o app coleta e o que não coleta. Não há servidor próprio, nem análise, nem SDK de anúncios; o único campo de texto livre é o apelido.
slug: why-the-store-page-says-sixteen-plus
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, classificação etária, privacidade, coleta de dados
image_alt: Uma folha de papel com uma grande marca 16+ e, ao lado, três bandejas pequenas e vazias rotuladas conta, análise e anúncios.
copy_review: quill 2026-12-11
---

Inkisle é um jogo tranquilo sobre ilhas e tinta, mas o silêncio não decide o aviso de idade. A página de uma loja precisa responder para quem é o jogo, e essa resposta tem de resistir ao mesmo tempo às regras de privacidade infantil de vários países. Definimos o aviso em 16 anos ou mais e limpamos tudo o que apontava para o lado contrário. Estamos desenvolvendo Inkisle para iOS. Ainda não há nenhuma página publicada na loja.

No código havia pouco a remover. Os doze idiomas do app nunca usaram as palavras crianças, infantil ou família, então não foi preciso reescrever tela alguma — só acrescentamos uma linha que informa a idade, em todos os idiomas. O texto da loja era o oposto: tinha uma linha inclinada para uma categoria infantil, e a mudamos para dizer com clareza que o jogo não é para crianças e não escolhe uma categoria infantil.

## O que o app coleta e o que não coleta

Anotamos as respostas olhando o código, não a memória, porque o formulário da loja as pede como sim ou não. Nada chega a um servidor nosso. No app não há conta, nem login, nem SDK de análise, nem SDK de anúncios, nem SDK de falhas. Os identificadores que um rastreador buscaria — o de publicidade e os vários do dispositivo — nem sequer são lidos.

O que existe é pouco. O apelido que você digita para o ranking é texto livre de dois a doze caracteres e fica salvo no dispositivo e, com o iCloud ativo, no seu próprio armazenamento privado do iCloud, não no nosso. No iOS o ranking envia só a pontuação ao Game Center; o apelido nunca vai junto. Os pagamentos, quando surgirem, são tratados pela própria loja.

## O rótulo que vem depois

A Apple e o Google pedem, ambos, um formulário de «quais dados você coleta», e nossa resposta honesta é: quase nenhum. Anotar isso é o ponto — uma lista curta que conseguimos defender vale mais que um parágrafo que não. Pode haver dois lugares que ainda precisem de uma etapa de idade mais adiante: o apelido de texto livre e os comentários, caso o site venha a ativá-los. Anotamos e não construímos. Também deixamos uma pergunta em aberto no registro: como a sincronização do apelido pelo iCloud e a pontuação do Game Center devem ser respondidas nos rótulos de privacidade ainda não está totalmente resolvido, e isso precisa ser conferido nos consoles das lojas antes de qualquer envio.

## FAQ

### O Inkisle coleta meus dados?

Nenhum dado vai a um servidor nosso. Não há conta, análise nem SDK de anúncios; o apelido fica no seu dispositivo ou no seu próprio iCloud.

### Por que 16 anos ou mais?

Definimos um único piso de idade para todo o estúdio e o escrevemos no app e no texto da loja, então nenhuma tela sugere que o jogo seja para crianças.
