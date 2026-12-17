---
title: Contexto e janela de contexto
source: 6acd08bc
---
## TL;DR

O **contexto** é tudo o que o modelo vê quando responde a você: as instruções do próprio Copilot, a
conversa até ali, os documentos que chegaram até ele e a sua mensagem. A **janela de contexto** é o
máximo que ele consegue receber de uma vez. Daí vêm duas coisas, e a segunda surpreende as pessoas: o
que não cabe é descartado, e as respostas começam a piorar *bem antes* de a janela encher.

## Por que isso importa

A resposta do Copilot depende do contexto dele. Mude o que entra, e a resposta muda; nada no modelo
mudou. Quando o Copilot parece piorar no meio de um chat, a causa quase sempre é o contexto: algo
importante foi empurrado para fora, algo irrelevante entrou no lugar, ou a parte útil ficou soterrada.

A maior parte disso você não controla. O Copilot decide boa parte do que o modelo lê. Mas o que você
anexa e o que você diz são seus, e são isso que muda a resposta.

## Como funciona

Cada vez que você envia uma mensagem, o modelo recebe mais ou menos isto, nesta ordem:

```mermaid
flowchart TB
  subgraph W["A janela de contexto"]
    A["As instruções do próprio Copilot<br/>(você não as vê)"]
    B["A conversa até aqui"]
    C["Documentos: abertos, anexados<br/>ou encontrados para você"]
    D["A sua mensagem"]
    E["Espaço que sobra para a resposta"]
  end
  A --> B --> C --> D --> E
```

Tudo o que está nessa caixa disputa o mesmo espaço, inclusive a resposta. Três propriedades importam
mais do que o tamanho da janela.

**A qualidade cai antes do limite.** Os modelos prestam atenção de forma menos confiável ao meio de um
contexto longo do que ao começo ou ao fim. Um fato soterrado na metade de um documento longo tem menos
chance de ser usado do que o mesmo fato perto do topo. Encher a janela não é o mesmo que aproveitá-la.

**O excesso é resolvido sem você.** Quando uma conversa fica maior do que a janela, algo precisa sair,
geralmente as mensagens mais antigas. Muitas vezes isso não faz diferença, e de vez em quando é
justamente a mensagem em que você disse de qual projeto estava falando.

**Contexto irrelevante atrapalha.** Um documento que não responde à pergunta não deixa a resposta
intacta. Ele dá ao modelo mais material com cara de plausível para se distrair. Mais não é melhor.

## Na prática na In Company

Um chat realista com a instrução de trabalho `SWI70000318` anexada:

1. "Resuma as etapas de inspeção."
2. "Só as que vêm antes do revestimento."
3. "O que a segunda exige?" Isso só funciona se a resposta à mensagem 2 ainda estiver lá.
4. "Redija uma nota para a equipe sobre isso."

Agora faça dar errado das duas formas habituais.

**Demais.** Você anexa mais cinco documentos "por via das dúvidas". As etapas de inspeção agora são uma
ilhota num contexto muito maior, e o resumo fica mais vago e começa a misturar etapas de outros
procedimentos.

**De menos.** O chat se estendeu, e a mensagem 2 ficou de fora. A nota redigida passa a cobrir, sem
alarde, todas as etapas de inspeção, e não só as que vêm antes do revestimento. Nenhum erro aparece. A
resposta simplesmente está errada, de um jeito que parece certo.

> [!IMPORTANT]
> As duas falhas são invisíveis na própria resposta. Confira a resposta contra o que você realmente
> pediu, principalmente no fim de um chat longo.

## Como usar bem

- **Comece um chat novo para uma tarefa nova.** É a forma mais simples de dar ao modelo um contexto
  limpo e relevante.
- **Dê a ele o documento certo, não todos os documentos.** Um arquivo relevante vale mais do que cinco
  possíveis.
- **Diga na sua mensagem o que importa.** Se uma restrição importa, como *só a Plant 1* ou *só antes do
  revestimento*, declare-a, e repita-a se o chat tiver se estendido.
- **Coloque o ponto principal no começo ou no fim.** Num pedido longo, não o enterre no meio.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| O Copilot "esquece" algo que você disse antes | Uma mensagem anterior foi descartada, ou está soterrada | Repita-a; comece um chat novo para uma tarefa nova |
| As respostas são boas no começo de um chat e ruins depois | A janela está enchendo e o conteúdo mais antigo é descartado | Comece um chat novo para cada tarefa |
| Anexar mais arquivos piorou a resposta | Material irrelevante está ocupando espaço e distraindo | Anexe só o que responde à pergunta |
| Um pedido longo colado é ignorado em parte | O meio de um contexto longo recebe menos atenção | Encurte-o; coloque o ponto principal no começo ou no fim |

## Termos-chave

**Contexto**: tudo o que o modelo vê quando responde.

**Janela de contexto**: o máximo que o modelo consegue receber de uma vez, incluindo a resposta.

**Truncamento** (*truncation*): descartar conteúdo, geralmente as mensagens mais antigas, para caber na
janela.

**Material de fundamentação** (*grounding material*): documentos colocados à frente do modelo para que
ele responda a partir deles, e não da memória.
