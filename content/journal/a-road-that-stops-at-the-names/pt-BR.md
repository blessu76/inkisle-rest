---
title: Um caminho que para no nome do mar
description: Na carta náutica de Inkisle, o caminho que sai de um mar subia reto através do próprio título do mar. Fizemos a linha de rota recuar educadamente para trás do nome e adicionamos um teste de pixels que a protege.
slug: a-road-that-stops-at-the-names
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, carta náutica, rota, ordem de desenho, contraste
image_alt: Uma linha de rota pontilhada que sobe de uma ilha em direção ao título de um mar e para pouco antes das letras.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

A carta náutica de Inkisle é um longo caminho de fases agrupadas em mares. Cada mar tem um título no topo. Uma linha de rota sai da ilha mais alta de um mar e sobe reta, e num celular estreito essa linha passava direto pelo nome do mar. Ainda dava para ler o nome — as letras eram desenhadas por cima —, mas a linha pontilhada aparecendo pelas frestas entre as letras parecia um erro, e era. Inkisle está em desenvolvimento para iOS.

## O que estava errado de fato

O título já era desenhado acima da rota na ordem das camadas, então não era um caso de o caminho cobrir o texto. O problema era que o título não tinha fundo: a maioria dos cabeçalhos de mar fica sobre uma pequena placa de papel, mas os simples não, então o caminho aparecia pelo espaço ao redor de cada letra. A rota que sai de um mar sobe da ilha mais alta daquele mar e cruza o cabeçalho, o que acontece na largura de um celular em mares específicos como o 22, o 2-3, o 5-4 e o 14-4.

## A correção

Medimos o lugar do título com a mesma fonte, escala e margens laterais que o cabeçalho usa, deixando um pequeno espaçamento, e então apagamos a rota dentro desse lugar. As ilhas ficam intactas; só a rota é desenhada em sua própria camada, e cada ponto medido é recortado dessa camada com uma borda suave e desfocada, então a linha some logo antes das letras em vez de ser cortada com uma linha dura. Quando um cartão de história está aberto, o cabeçalho fica oculto, então aí não é preciso recorte. Nada mais no cabeçalho — suas cores, sua placa nos mares de papel, seu lugar — mudou.

## O teste

Agora um teste verifica isso diretamente. Para um conjunto de mares e duas larguras, ele confirma que o título "concluído" fica dentro do lugar recortado e, nos mares em que a rota passa sob o título, desenha os mesmos pixels duas vezes, com e sem o caminho, e exige zero pixels diferentes sob as letras. Antes da correção essa contagem não era zero; depois, é. A mudança foi feita sobre a linha principal atual, então a correção fica sobre o código mais recente.

## O que não verificamos

A correção foi conferida com renders de teste, em que a fonte é um marcador de blocos, em duas larguras e dois idiomas. Numa tela larga (um iPad na horizontal) a rota passa ao lado do título; confirmamos que esse layout ainda passa em seu próprio teste, mas não o refotografamos. Numa largura muito estreita (320), um título em inglês que quebra em duas linhas ainda pode tocar a borda da ilha de cima; esse layout é anterior a esta mudança e está fora do escopo aqui. Não o vimos num celular de verdade.

## Perguntas frequentes

### Por que uma linha pontilhada cruzava o nome do mar na carta de Inkisle?

A rota que sai de um mar subia de sua ilha mais alta e cruzava o cabeçalho, e os cabeçalhos simples não tinham fundo para escondê-la. Agora a linha é apagada onde está o título.

### As ilhas se moveram?

Não. Só o desenho da linha de rota mudou; as posições das ilhas, as cores e o próprio cabeçalho continuam iguais.
