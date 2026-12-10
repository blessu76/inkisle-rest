---
title: Um som que segue o botão de silencioso
description: Um pedido interno nos levou a conferir se os ajustes de som e vibração do Inkisle funcionam de fato. Percorremos o caminho de ponta a ponta e não achamos defeito. No iPhone o som segue o botão de silencioso de propósito, e a vibração não tem ajuste próprio.
slug: sound-follows-the-silent-switch
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, som, vibração, botão de silencioso
image_alt: Um celular com o botão de silencioso ativado, um pequeno alto-falante riscado ao lado e uma marca suave de vibração.
copy_review: quill 2026-12-11
---

Um pedido interno nos pediu para conferir se os ajustes de som e vibração do Inkisle realmente chegam ao alto-falante e ao motor — com a nota de que, mesmo ligados, em alguns jogos parecia não sair nada. Antes de mudar qualquer coisa, percorremos todo o caminho no Inkisle — do botão dos ajustes, passando pelo valor salvo, até onde um som é tocado e onde a vibração dispara — e o caminho estava intacto de ponta a ponta. Não achamos defeito para corrigir no código. Estamos desenvolvendo Inkisle para iOS.

No iPhone o som usa a categoria de áudio ambient, que segue o botão de silencioso de propósito: com o celular no silencioso, os efeitos ficam quietos. Essa é a resposta mais provável para “liguei o som e não ouvi nada”, e é uma escolha de produto, não um defeito. A vibração é um único toque médio ao capturar uma ilha, sempre ligada, sem ajuste próprio — então não há ajuste de vibração no Inkisle que possa falhar.

Uma lacuna nós fechamos: a linha que dispara a vibração de captura não tinha teste, então uma edição futura poderia romper a conexão em silêncio. Agora tem. Duas perguntas ficaram resolvidas, não abertas. O som continua seguindo o botão de silencioso — por isso a tela de ajustes já diz isso — e um interruptor de vibração fica na lista de pré-lançamento, para ser somado a esse texto se algum dia vier.

## Perguntas frequentes

### Por que não há som com o celular no silencioso?

Os efeitos usam a categoria de áudio ambient, que segue o botão de silencioso de propósito.

### Existe um ajuste para a vibração?

Não. É um único toque médio ao capturar, sempre ligado, sem ajuste próprio.
