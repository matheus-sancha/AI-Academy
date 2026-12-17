---
title: Clareza e especificidade
source: 22ca9c6f
---
## TL;DR

Um prompt vago recebe uma resposta vaga, porque o modelo preenche cada lacuna que você deixa com o que for
mais típico. As orientações da Microsoft para o Copilot citam quatro coisas que um bom prompt declara: o
**objetivo** (o que você quer que seja feito), o **contexto** (por que, e para quem), a **fonte** (a partir
do que trabalhar) e as **expectativas** (tamanho, tom, formato, e o que fazer quando a fonte não cobrir
algo). A meta é a da própria Microsoft: deixar o mínimo possível para interpretação.

## Por que isso importa

*"Resuma esta QN"* é um pedido perfeitamente razoável para um colega, porque um colega sabe para quem é o
resumo, que tamanho ele deve ter e que não pode chutar. O Copilot não sabe nada disso. Cada escolha não dita
recebe a resposta mais genérica disponível: um parágrafo de tamanho médio, voltado para ninguém em
particular, que às vezes acrescenta um detalhe com cara de provável que o documento nunca teve
({{topic:hallucination}}).

Ser específico não é questão de ser educado ou prolixo. Cada detalhe que você acrescenta elimina uma forma
de a resposta errar o alvo.

## Como funciona

O treinamento da Microsoft para o Copilot Chat divide um prompt em quatro elementos:

| Elemento | A pergunta que ele responde | Exemplo |
|---|---|---|
| **Objetivo** | O que você quer que o Copilot faça, e o que deve voltar? | *Resuma esta QN em cinco títulos curtos* |
| **Contexto** | Por que você precisa, e para quem é? | *Para a reunião de produção de amanhã; os líderes de equipe não leem códigos do SAP* |
| **Fonte** | Onde ele deve procurar? | *Use só o texto da QN abaixo* |
| **Expectativas** | Como a resposta deve ser entregue? | *Até 120 palavras, linguagem simples, todos os códigos por extenso* |

O objetivo é o único elemento que não pode faltar. Os outros três são o que transforma uma resposta razoável
na resposta de que você precisava.

Mais dois hábitos vêm das orientações de engenharia de prompts da Microsoft:

- **Dê uma saída a ele.** Diga o que fazer quando a fonte não cobrir algo: *"Se a QN não disser, escreva
  'não informado'."* Sem isso, a continuação mais provável é uma resposta, e ele vai escrever uma.
- **Não se contradiga.** *"Breve, mas completo"* pede duas coisas sem dizer qual vence. O modelo escolhe, e
  você não tem como prever qual.

## Na prática na In Company

Você tem o texto da notificação de qualidade `300001234` e uma reunião de produção amanhã cedo.

**A versão vaga**

> Resuma esta QN.

O que volta é um parágrafo que repete `XT-V2-1042`, `0020` e `PRJ-2031` sem explicar nenhum deles, e
termina assim: *"A porosidade provavelmente foi causada por contaminação da superfície do furo."* A QN não
diz nada disso. Nada no prompt dizia *só o que a QN afirma*, e uma causa provável é exatamente o tipo de
coisa que um resumo de defeito costuma ter.

**A versão específica**

> Estou me preparando para a reunião de produção de amanhã. Resuma a notificação de qualidade abaixo para
> os líderes de equipe, que não leem códigos do SAP.
>
> Use só o texto da QN. Diga o que foi encontrado, em qual peça e unidade, em qual operação, o que foi
> feito até agora e o que ainda está em aberto. Use até 120 palavras, em linguagem simples, com todos os
> códigos por extenso. Se a QN não disser algo, escreva "não informado" em vez de chutar.
>
> \---
> *(texto da QN 300001234)*
> \---

Relacione com os quatro elementos: a primeira frase é o **contexto**; *resuma… para os líderes de equipe*
é o **objetivo**; *use só o texto da QN* é a **fonte**; o resto são as **expectativas**, incluindo a saída.
A resposta agora diz que a unidade está retida na operação de revestimento e que nenhuma causa e nenhuma
disposição foram registradas ainda. Isso é menos satisfatório do que uma causa, e é verdade.

> [!TIP]
> Leia o seu prompt como se você fosse um recém-contratado que o recebeu sem nenhuma outra explicação.
> Cada pergunta que você precisaria fazer é uma lacuna que o Copilot vai preencher por conta própria.

## Como usar bem

- **Comece pelo objetivo**, numa frase, e depois diga para quem é e o que usar.
- **Diga qual é o público.** Ele decide o vocabulário, o tamanho e o que precisa ser explicado, mais do que
  qualquer outra coisa.
- **Diga o que não fazer** quando isso importar: não chutar uma causa, não acrescentar recomendações.
- **Sempre dê uma saída a ele** para tudo o que ele talvez não encontre.
- **Escreva por extenso as abreviações da própria In Company** na primeira vez. Siglas internas são onde o
  conhecimento genérico tem mais chance de preencher o significado errado.

Os mesmos quatro elementos, escritos uma vez para todos os usuários, são a forma como um agente recebe as
instruções dele: {{topic:writinginstructions}}.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma resposta genérica, de tamanho médio | Nada dizia para quem era nem que tamanho devia ter | Diga qual é o público e um tamanho |
| Um detalhe plausível que a fonte não contém | Nenhuma fonte declarada, nenhuma saída | *Use só…*, mais *"escreva 'não informado'"* |
| Ele ignorou metade do pedido | Instruções conflitantes; ele escolheu uma | Elimine o conflito, ou diga qual vence |
| A resposta explica errado um código da In Company | Ele preencheu uma sigla interna com um significado comum | Escreva o código por extenso no prompt |

## Termos-chave

**Objetivo**: o que você quer que seja feito, e o que deve voltar.

**Fonte**: o material a partir do qual o Copilot deve trabalhar.

**Expectativas**: como a resposta deve ser entregue: tamanho, tom, formato, público.

**Saída** (*out*): uma instrução sobre o que fazer quando a fonte não cobre a pergunta.
