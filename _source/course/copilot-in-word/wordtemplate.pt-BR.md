---
title: Começando por um modelo controlado
source: c5da17b7
---
## TL;DR

Um documento controlado tem uma estrutura obrigatória, e um rascunho que a ignora custa mais para corrigir do
que economizou. Então comece pelo modelo, mantenha os títulos dele e use o Copilot para **preencher uma seção
de cada vez** a partir de uma fonte, não para inventar a forma. Um rascunho do Copilot **não é uma revisão
liberada**. Ele não tem número nem aprovação, e passa pela mesma revisão que qualquer coisa que você digitou.

## Por que isso importa

Na In Company, todo documento controlado novo começa pelo `GWI70000027`, o *Controlled Document Authoring
Template*. Peça ao Copilot *"uma instrução de trabalho para registrar a espessura do revestimento"* e você
recebe os títulos e a ordem dele, com seções que o modelo não tem e sem nenhuma das que ele exige. Agora você
está corrigindo a forma antes que alguém possa revisar o conteúdo.

O segundo risco é mais discreto. Um rascunho que o Copilot deixou com cara de pronto é tratado como pronto.

## Como funciona

### Duas formas de começar por um modelo

<!-- verified tenant=2026-10 -->
**No Word:** abra o modelo e peça ao Copilot para redigir dentro dele. A Microsoft lista isso entre as
capacidades do Copilot no Word: começar por um modelo ou por um documento existente e redigir conteúdo novo
*mantendo a formatação e a estrutura dele*.

<!-- unknown since=2026-12 -->
**Pelo aplicativo Microsoft Copilot:** selecione **Aplicativos e mais** (*Apps and more*) e depois **Criar**
(*Create*). Em *O que você quer criar?* (*What do you want to create?*), escolha **Procurar todos os modelos**
(*Browse all templates*), ou **Procurar modelos da marca** (*Browse brand templates*) para os modelos da sua
própria organização, que só aparecem se ela os tiver configurado. O caminho foi conferido na interface em
inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Se o `GWI70000027` não estiver em **Procurar modelos da marca** (*Browse brand templates*), abra-o de onde a
sua equipe costuma pegar os modelos controlados. O caminho foi conferido na interface em inglês; os nomes em
português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### Preencha, não dê forma

| Você pede | O que o Copilot decide |
|---|---|
| *"Escreva uma instrução de trabalho para…"* | Os títulos, a ordem e o conteúdo |
| *"Preencha a seção Scope deste documento a partir de…"* | O conteúdo de uma seção, dentro de uma estrutura que já está certa |

Peça o segundo. É o {{topic:decompose}} aplicado a um documento: uma seção, uma fonte, um prompt, conferido
antes do próximo.

### O que um rascunho é, e o que ele não é

| | Revisão liberada | Rascunho do Copilot |
|---|---|---|
| Tem número de documento e letra de revisão | Sim | Não |
| Revisado e aprovado | Sim | Não |
| É a base para executar o trabalho | Sim | Nunca |

O Copilot não consegue liberar nada, e não sabe o que está liberado.

## Na prática na In Company

### Uma nova Local Work Instruction

A célula de revestimento precisa de uma Local Work Instruction (LWI) para registrar as leituras de espessura
do revestimento. Você abre o `GWI70000027`. Os títulos dele são *Purpose*, *Scope*, *References*, *Safety*,
*Procedure*, *Records* e *Revision history*. Não peça o documento inteiro ao Copilot. Preencha uma seção:

> *Preencha a seção Procedure deste documento a partir de /SWI70000318, seção 5. Use etapas numeradas.
> Mantenha os títulos deste documento e não acrescente nenhum. Onde a fonte não disser algo, escreva
> [A CONFIRMAR] em vez de chutar.*

Leia as etapas contra a seção 5. O limite continua sendo *"não menos que 3,0 mm em todos os pontos de
medição"*? Cada `[A CONFIRMAR]` é uma pergunta para o líder da célula. Depois passe para *Records*, com o
prompt dela.

### As seções que devem ficar longe do Copilot

- **References.** Confira cada número de documento que o Copilot escrever. Um número no formato certo que não
  existe é exatamente o preenchimento de lacuna de {{topic:hallucination}}.
- **Revision history e aprovações.** Deixe-as em branco. O processo de liberação as preenche, e um aprovador
  ou uma data inventados são piores do que um espaço em branco.

## Como usar bem

- **Uma seção por prompt**, cada uma com a fonte indicada.
- **Peça um marcador, não um chute**, onde a fonte não diz nada.
- **Nunca deixe que ele preencha números, letras de revisão, aprovadores ou datas.**
- **Marque o arquivo como rascunho** até ele ser liberado, e revise-o como se fosse trabalho seu.

## Prompts para experimentar

### Uma seção, com escopo definido (antes e depois)

**Ponto de partida:** o `GWI70000027` aberto como a nova LWI.

**Prompt fraco:**

```text
Escreva a seção Scope.
```

**Resultado:** um escopo para todo o revestimento em todas as unidades da In Company.

**Prompt melhorado:**

```text
Preencha a seção Scope deste documento. Esta LWI cobre só o registro das leituras de espessura do revestimento na célula de revestimento, conforme a seção 5 da SWI70000318. Mantenha os títulos deste documento. Onde você precisaria chutar, escreva [A CONFIRMAR].
```

**Confira:** o escopo cita a célula e a tarefa, e nada mais amplo.

### Os registros que a seção Procedure pede

**Ponto de partida:** o rascunho com *Procedure* preenchida e conferida.

```text
Preencha a seção Records deste documento. Liste só os registros que a seção Procedure pede, um por linha: o que é registrado e onde. Onde a seção Procedure não disser onde, escreva [A CONFIRMAR].
```

**Confira:** cada registro corresponde a uma etapa de *Procedure*. Um número de formulário que o Copilot
forneceu é um chute.

### A estrutura se manteve?

<!-- unknown since=2026-12 -->
**Ponto de partida:** o rascunho terminado, com o painel em **Somente chat** (*Chat only*)
({{topic:wordask}}).
<!-- /unknown -->

```text
Liste os títulos deste documento na ordem. Compare-os com: Purpose, Scope, References, Safety, Procedure, Records, Revision history. Aponte qualquer título que esteja faltando, tenha sido renomeado ou acrescentado.
```

**Confira:** os títulos você mesmo também. Esta é uma conferência rápida, não uma aprovação.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Títulos renomeados, reordenados ou acrescentados | Você pediu o documento inteiro | Preencha uma seção de cada vez e diga *mantenha os títulos* |
| *References* lista um documento que não existe | Ele preencheu uma lacuna com um número provável | Confira cada número onde os documentos são liberados |
| Um rascunho circula como se estivesse aprovado | Ele tem cara de pronto | Marque-o como rascunho e mande-o para revisão |

## Termos-chave

**Documento controlado**: um documento cuja estrutura, revisão e liberação seguem regras, como uma instrução
de trabalho ou um SOP.

**Modelo** (*template*): o documento por onde começa um documento controlado novo. Na In Company, o
`GWI70000027`.

**Revisão liberada**: a versão aprovada, com número e letra de revisão. O trabalho é feito com base nela,
nunca num rascunho.
