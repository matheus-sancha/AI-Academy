---
title: Redigindo e reescrevendo
source: bdb65d6c
---
## TL;DR

O Copilot no Word escreve de dois jeitos: ele **redige** a partir de uma descrição e **reformula** um trecho
que você já tem: mais curto, mais simples, mais formal, ou como tabela. Reformular é o mais forte, porque o
conteúdo já é seu. Redigir a partir de uma descrição é o mais fraco, porque nada o restringe. De qualquer
forma, quem escolhe o que fica é você, e quem responde por isso também.

## Por que isso importa

O Copilot ajuda diante de uma página em branco e diante de um parágrafo denso, e o risco é diferente. Uma
reformulação pode tirar sem alarde uma palavra que importava. Um rascunho feito a partir de uma descrição pode
encher uma nota de números que parecem certos e não são os da In Company, porque o modelo escreve o que é
*provável* ({{topic:llm}}), e uma espessura provável não é a sua espessura.

## Como funciona

### Redigindo

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Coloque o cursor onde o texto novo deve entrar, ou abra um documento em branco, depois abra o Copilot e
descreva o que você quer: assunto, público, tom, formato e tamanho. Selecione **Gerar** (*Generate*). Você
pode manter o resultado, descartá-lo, gerá-lo de novo ou refiná-lo com um prompt de continuação. Para redigir
a partir de um arquivo específico, digite **/** e escolha-o, se ele estiver disponível. O caminho foi
conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### Reformulando

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Selecione o texto e abra o Copilot pela pequena barra de ferramentas que aparece ao lado da seleção, ou pelo
documento. Use **Reescrita automática** (*Auto Rewrite*), ou peça o que você quer: *"mais curto"*, *"mais
simples, para novos operadores"*, *"transforme isto numa tabela com as colunas etapa, verificação e
limite"*. Depois escolha **Substituir** (*Replace*), **Inserir abaixo** (*Insert below*) ou **Gerar
novamente** (*Regenerate*). O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### De onde vem o conteúdo

| Você começa de | O que preenche a página | Falha típica |
|---|---|---|
| Só uma descrição | A noção do modelo sobre o que é provável | Detalhes inventados: limites, etapas, números de documento |
| Um arquivo que você referencia com **/** | Esse arquivo, até onde o prompt o mantém ali | Coisas acrescentadas que o arquivo nunca disse |
| Um texto que você selecionou | O seu próprio texto | Uma ressalva tirada ou suavizada na nova redação |

Quanto mais do conteúdo já for seu antes de o Copilot começar, menos ele inventa: a fundamentação
({{topic:hallucination}}) aplicada à escrita.

## Na prática na In Company

### Uma nota para novos operadores de revestimento

Você precisa de uma nota de uma página que conduza novos operadores pela inspeção do revestimento. A versão
rápida:

> *Escreva uma nota de uma página para novos operadores sobre a inspeção do revestimento.*

Ela volta bem organizada, e diz que a espessura mínima do revestimento é **2,5 mm**. Nada informou a ele o
número da In Company, então ele escreveu um plausível. Descarte-a.

A versão fundamentada diz qual é a fonte e os limites que ela impõe:

> *Redija uma nota de uma página para novos operadores de revestimento a partir de /SWI70000318, seções 4 e
> 5. Mantenha cada número e limite exatamente como está no documento. Não acrescente nenhum requisito que ele
> não contenha. Termine com: "A seção 5 da SWI70000318 prevalece."*

Agora o mínimo aparece como *"não menos que 3,0 mm em todos os pontos de medição"*, porque veio do documento.
Confira mesmo assim, junto com todos os outros números.

A nota não é um documento controlado, e é por isso que a última linha dela aponta para a instrução de
trabalho.

## Como usar bem

- **Redija a partir de um arquivo, não de uma descrição**, sempre que o conteúdo existir em algum lugar.
- **Diga o que não acrescentar.** *"Não acrescente requisitos"* e *"mantenha cada número como está"* são
  restrições de que um rascunho precisa ({{topic:clarity}}).
- **Prefira reformular a redigir.** Escreva você mesmo o conteúdo bruto e deixe o Copilot ajeitar a forma.
<!-- unknown since=2026-12 -->
- **Use Inserir abaixo** (*Insert below*) **quando a redação importar**, e compare antes de apagar qualquer
  coisa.
<!-- /unknown -->
- **Confira cada número, nome e referência de documento** contra a fonte. As próprias orientações da
  Microsoft dizem o mesmo: é você quem decide o que manter, revisar ou remover.
- **Itere com continuações** em vez de gerar de novo e torcer ({{topic:iterate}}).

## Prompts para experimentar

### Uma nota de passagem de turno a partir de uma QN (antes e depois)

**Ponto de partida:** o texto da QN `300001234` colado num documento e selecionado.

**Prompt fraco:**

```text
Transforme isto numa nota de passagem de turno.
```

**Resultado:** uma nota bem arrumada, com uma causa provável e uma data de liberação. A QN não registra
nenhuma das duas.

**Prompt melhorado:**

```text
Transforme este texto da QN numa nota de passagem de turno de cinco linhas para o próximo turno: a unidade, a ordem de serviço, o que foi encontrado, o que está retido e quem decide o próximo passo. Onde a QN não disser algo, escreva "não registrado". Não chute uma causa nem uma data.
```

**Confira:** cada linha contra a QN. A causa e a data de liberação devem aparecer como *não registrado*.

### Mais simples, com os limites intactos

**Ponto de partida:** um trecho com um limite, selecionado.

```text
Reescreva isto em linguagem simples para novos operadores. Mantenha cada número, unidade e ressalva exatamente como está, incluindo "não menos que" e "em todos os pontos de medição".
```

<!-- unknown since=2026-12 -->
**Confira:** escolha **Inserir abaixo** (*Insert below*) e compare os limites palavra por palavra.
<!-- /unknown -->

### Um rascunho a partir do arquivo certo

**Ponto de partida:** um documento em branco. Digite **/** para referenciar o `DGL70000009`.

```text
A partir de /DGL70000009, seção 3, redija meia página para novos operadores sobre por que o revestimento mínimo é de 3,0 mm. Use só os valores dessa seção. Termine com: "A SWI70000318 define o requisito."
```

**Confira:** os três valores contra a seção 3, e se o rascunho explica os 3,0 mm sem afirmar que é ele quem os
define.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Limites plausíveis que não são os da In Company | Redigido a partir de uma descrição, sem nada que o fundamentasse | Referencie o documento com **/**, ou escreva você mesmo os números |
| *"Não menos que 3,0 mm"* virou *"cerca de 3 mm"* | Uma reescrita mais simples suavizou uma ressalva | Use Inserir abaixo (*Insert below*), compare e mantenha a redação original nos limites |
| A **/** não oferece o arquivo | Ele não está disponível para o Copilot de onde você está | Abra o arquivo, ou cole a seção ({{topic:sensitive}}) |
<!-- /unknown -->

## Termos-chave

**Rascunho**: um texto novo que o Copilot escreve a partir de um prompt, opcionalmente a partir de um arquivo
que você referencia.

**Reformulação**: o Copilot reescrevendo um texto que você selecionou: mais curto, mais simples, em outro tom,
ou como tabela.

<!-- unknown since=2026-12 -->
**Inserir abaixo** (*Insert below*): mantém o seu original e coloca a versão do Copilot embaixo, para você
comparar.
<!-- /unknown -->
