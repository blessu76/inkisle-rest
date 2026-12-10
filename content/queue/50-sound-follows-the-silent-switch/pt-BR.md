---
title: Um som que segue o botão de silencioso
description: Percorremos de ponta a ponta o caminho do som e da vibração do Inkisle e não achamos defeito. No iPhone o som segue o botão de silencioso de propósito, e a vibração não tem ajuste próprio.
slug: sound-follows-the-silent-switch
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, som, vibração, botão de silencioso
image_alt: Um celular com o botão de silencioso ativado, um pequeno alto-falante riscado ao lado e uma marca suave de vibração.
copy_review: quill 2026-12-08
---

Um jogador nos disse que faltavam o som e a vibração mesmo com ambos ligados. Antes de mudar qualquer coisa, percorremos todo o caminho no Inkisle — do botão dos ajustes, passando pelo valor salvo, até onde um som é tocado e onde a vibração dispara — e o caminho estava intacto de ponta a ponta. Não achamos defeito para corrigir no código. Estamos desenvolvendo Inkisle para iOS.

No iPhone o som usa a categoria de áudio ambient, que segue o botão de silencioso de propósito: com o celular no silencioso, os efeitos ficam quietos. Essa é a resposta mais provável para “liguei o som e não ouvi nada”, e é uma escolha de produto, não um defeito. A vibração é um único toque médio ao capturar uma ilha, sempre ligada, sem ajuste próprio.

Uma lacuna nós fechamos: a linha que dispara a vibração de captura não tinha teste, então uma edição futura poderia romper a conexão em silêncio. Agora tem. Se a vibração merece seu próprio interruptor, e se o som deveria ignorar o botão de silencioso, são decisões que deixamos abertas — ambas mudariam o texto da tela de ajustes, então andam juntas.

## Perguntas frequentes

### Por que não há som com o celular no silencioso?

Os efeitos usam a categoria de áudio ambient, que segue o botão de silencioso de propósito.

### Existe um ajuste para a vibração?

Não. É um único toque médio ao capturar, sempre ligado, sem ajuste próprio.
