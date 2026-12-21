---
title: Passar para um Flutter novo com um único portão
description: O Inkisle roda sobre um kit de app compartilhado. Quando a cadeia de ferramentas passou para o Flutter 3.50.1, não atualizamos e torcemos. Fixamos um único critério de aceite e deixamos a mudança do kit subir junto.
slug: moving-to-flutter-3-50-in-one-gate
lang: pt-BR
translation_of: en
category: making-of
keywords: Inkisle, Flutter, kit de app, atualização, testes
image_alt: Duas folhas de papel empilhadas, a de baixo rotulada com uma versão antiga, e uma única linha de portão grossa cruzando as duas.
copy_review: quill 2026-12-11
---

O Inkisle não é um único código que se sustenta sozinho. O jogo fica sobre um kit de app compartilhado usado por vários aplicativos, e o kit fica sobre o próprio Flutter. Quando a cadeia de ferramentas se move, tudo o que está acima se move junto, e a parte arriscada nunca é o número da versão — é o que muda em silêncio por baixo. Estamos desenvolvendo o Inkisle para iOS e Android.

Então amarramos os dois movimentos em vez de fazê-los um de cada vez. A subida para o Flutter 3.50.1 e uma mudança do kit ficaram presas a um único conjunto de critérios de aceite: passa o portão verde, a folha do apelido fica certa no claro e no escuro, uma compilação sobrescreve o save de outra mais antiga sem perder progresso, e o pacote de lançamento do Android passa por uma checagem dos seus arquivos de ponto. Uma lista, conferida uma vez, antes de qualquer um dos dois movimentos contar como pronto.

Partimos de dois estados conhecidos, e não de um palpite. Um ramo era o par mais antigo — compilação 24 sobre o kit 0.5.0. O outro era a compilação que já tinha passado uma rodada de TestFlight sobre um kit mais novo, o que carrega iCloud e Game Center. Escolher entre eles é a decisão real; os números de versão só a descrevem.

## O que o portão de fato apanha

Numa primeira passada validamos o candidato rodando a análise do Dart e compilando para um simulador de iPhone de 375 pontos, onde salvamos um apelido e um registro um a um e os lemos de volta. É justamente esse tipo de verificação que uma subida de versão costuma quebrar em silêncio — não a compilação, mas as pequenas coisas lembradas. A razão de um portão único é que a falha aparece num só lugar, num só momento, em vez de surgir dias depois como um save que não carrega.

Escrevemos isto enquanto a verificação ainda roda, então dizemos com franqueza: os critérios estão fixados, as primeiras passadas estão verdes, e as duas últimas — o caso de sobrescrever o save e a checagem do pacote do Android — são as que faltam confirmar antes de darmos por pronto. Preferimos publicar o portão como ele está a anunciar uma versão que ainda não terminamos de provar.

## FAQ

### Por que subir o Flutter e o kit juntos?

Porque o risco está no que muda por baixo, não no número da versão. Um único portão de aceite cobre os dois movimentos de uma vez.

### O que o portão verifica?

O portão verde, a folha do apelido no claro e no escuro, que um save antigo sobreviva a uma compilação nova, e a checagem dos arquivos de ponto do pacote do Android.
