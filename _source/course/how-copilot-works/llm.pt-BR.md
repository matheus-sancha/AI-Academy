---
title: O que é um LLM
source: eda31c43
---
## TL;DR

Um modelo de linguagem grande (LLM), o motor dentro do Copilot, é treinado com uma quantidade enorme de
texto para fazer uma única coisa: dado um texto, prever o que vem a seguir. Tudo o que o Copilot faz,
de responder a uma pergunta a resumir uma instrução de trabalho ou redigir um e-mail, é essa mesma
habilidade aplicada. O modelo não tem banco de dados, não tem memória entre conversas e não tem como
saber se o que escreve é verdade. O que ele tem é um ótimo senso do que *parece* certo. Isso o torna
muito útil, e é exatamente por isso que você continua conferindo o trabalho dele.

## Por que isso importa

Quase tudo o que o Copilot faz de surpreendente vem de prever o próximo trecho de texto:

- Ele responde diferente na segunda vez, porque a previsão é probabilística.
- Ele inventa um número de documento plausível, porque um número de documento plausível é o que vem a
  seguir.
- Ele perde de vista algo dito no começo de um chat longo, porque nada permanece se não for enviado de
  novo.
- Ele se sai melhor quando você mostra um exemplo, porque exemplos mudam o que é provável vir a seguir.

Tenha em mente que "ele prevê o próximo trecho de texto" e nada disso é misterioso. Pense nele como um
colega que consulta as coisas, e as quatro situações ficam incompreensíveis.

## Como funciona

O **treinamento** mostra ao modelo uma quantidade imensa de texto e pede, repetidamente, que ele preveja
um próximo trecho escondido, ajustando-o um pouco a cada vez que ele erra. Uma segunda etapa, o
**ajuste por instruções** (*instruction tuning*), usa exemplos de boas respostas para transformar algo
que só continua textos em algo que se comporta como um assistente.

A **geração** divide o seu texto em pedaços pequenos chamados tokens. O modelo calcula uma probabilidade
para cada próximo pedaço possível, escolhe um, acrescenta-o e roda de novo. A resposta é montada um
pedaço de cada vez, e é por isso que as respostas do Copilot aparecem palavra por palavra.

```mermaid
flowchart LR
  A["Seu texto<br/>(pergunta + o que estiver anexado)"] --> B[Divide em tokens]
  B --> C[Modelo]
  C --> D["Probabilidade para<br/>cada próximo token"]
  D --> E[Escolhe um]
  E --> F[Acrescenta]
  F --> C
  F --> G[Resposta]
```

Daí vêm três consequências.

**Ele não guarda estado** (*stateless*). O modelo não se lembra de nada. Um chat só parece contínuo
porque o Copilot reenvia a conversa a ele a cada vez.

**O conhecimento próprio dele é congelado e impreciso.** Ele nunca viu os documentos da In Company e não
consegue distinguir algo que conhece bem de algo que absorveu pela metade de uma única página ruim da
web.

**Não existe etapa de checagem de fatos.** Uma resposta confiante, bem formatada e completamente errada
não lhe custa mais esforço do que uma certa.

## Na prática na In Company

Pergunte ao Copilot Chat, sem nada anexado: *"Resuma a notificação de qualidade 300001233."*

O modelo consegue escrever um resumo bem estruturado de *uma* notificação de qualidade. Ele não consegue
resumir *aquela* notificação, a menos que ela esteja à frente dele, então gera uma plausível: formato
certo, vocabulário certo, conteúdo inventado.

Quando o Copilot acerta, é porque o material real chegou ao modelo: um documento que você tinha aberto
ou anexado, ou conteúdo encontrado para você. **Garantir que ele tenha o material certo é a parte que
você controla.**

> [!NOTE]
> É por isso que "qual Copilot é o mais inteligente" costuma ser a pergunta errada para começar. Um modelo
> capaz sem nada para ler vai inventar; um modelo comum com o documento certo vai reproduzi-lo
> corretamente.

## Como usar bem

- **Não conte com nada sendo levado adiante.** O modelo não se lembra de nada. Se o Copilot precisa de
  um fato, um arquivo ou uma preferência, informe nesta conversa.
- **Trate o que ele "sabe" como pano de fundo, não como fonte.** Ele é excelente em linguagem e
  estrutura, e não serve de fonte nenhuma para um número de documento, procedimento, status ou data da
  In Company.
- **Separe "está bem escrito" de "está certo".** O Copilot não dá nenhum sinal de qual dos dois você
  tem à frente.
- **Confira, não pergunte de novo.** Para tudo o que precisa ser exato, compare com a fonte.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma resposta confiante sobre um documento da In Company erra os detalhes | O Copilot nunca viu o documento | Abra ou anexe o documento e peça ao Copilot que responda a partir dele. Nenhuma reformulação resolve isso |
| Ele "esqueceu" o que você disse ontem | O modelo nunca se lembra; qualquer memória é um recurso do produto construído em volta dele | Repita o que importa no chat em que você está |
| As respostas pioram à medida que o chat cresce | O conteúdo mais antigo é descartado, ou a parte útil fica soterrada | Veja {{topic:context}}; comece um chat novo para uma tarefa nova |
| A mesma pergunta dá respostas diferentes | Amostragem: comportamento normal, não um defeito | Confira na fonte em vez de perguntar de novo até gostar de uma |

## Termos-chave

**Modelo de linguagem grande (LLM)**: um modelo treinado para prever o próximo trecho de texto.

**Token**: o pequeno pedaço de texto que um modelo lê e escreve, muitas vezes parte de uma palavra.

**Sem estado** (*stateless*): que não guarda nada entre uma solicitação e outra. Qualquer continuidade
vem do aplicativo.

**Fundamentação** (*grounding*): colocar conteúdo confiável à frente do modelo para que ele responda a
partir dele, e não da memória. Veja {{topic:hallucination}}.
