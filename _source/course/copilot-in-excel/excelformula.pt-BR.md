---
title: As fórmulas que ele escreve, e como conferi-las
source: 86891eb5
---
## TL;DR

O Copilot explica uma fórmula que você não entende e propõe uma para um resultado que você descreve. As duas
coisas precisam ser conferidas. Leia a fórmula contra o que você pediu e teste-a em linhas cuja resposta você
conhece, incluindo uma exatamente no limite. Uma fórmula que erra do mesmo jeito em todas as linhas parece
perfeitamente certa num gráfico.

## Por que isso importa

Uma fórmula errada está errada em todas as linhas que preenche, inclusive nas acrescentadas depois, e
resultados arrumados parecem mais confiáveis do que um texto. A maioria dos erros de fórmula não gera erro
nenhum; eles respondem a outra pergunta: `>` onde você precisava de `>=`, a coluna do limite de resistência no
lugar da coluna do limite de escoamento, um limite digitado na fórmula que ninguém atualiza.

## Como funciona

### Três formas de o Copilot escrever fórmulas

<!-- verified tenant=2026-10 -->
- **No painel do Copilot.** Descreva a coluna que você quer (*"acrescente uma coluna que…"*), e o Copilot a
  acrescenta e explica como a fórmula funciona. Ele também consegue montar uma pesquisa em outra planilha,
  normalmente com `XLOOKUP`.
- **Preenchimento de fórmulas.** Digite `=` numa célula e o Copilot sugere uma fórmula inteira a partir dos
  cabeçalhos, das células próximas e das tabelas, com uma prévia do resultado e uma explicação curta.
- **Fórmula por exemplo.** Digite alguns valores que seguem um padrão e o Copilot sugere uma fórmula para
  preencher o resto da coluna.

<!-- unknown since=2026-12 -->
Os dois recursos de sugestão podem ser desligados: no Excel para Windows, em **Arquivo** (*File*) >
**Opções** (*Options*) > **Copilot**; na web, em **Arquivo** (*File*) > **Opções** (*Options*) >
**Configurações do Copilot** (*Copilot Settings*). O caminho foi conferido na interface em inglês; os nomes
em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### Explicando uma fórmula

Selecione uma célula e peça ao Copilot para explicar a fórmula dela, ou diga qual é a célula (*"Explique a
fórmula em D3"*). É o uso de baixo risco: a barra de fórmulas mostra a fórmula inteira, para você conferir a
explicação contra ela.

### Lendo uma fórmula

Toda fórmula começa com `=` e contém até quatro tipos de coisa: **funções** (`IF`, `SUM`), **referências** a
células ou colunas, **constantes** (`485`) e **operadores** (`>=`). Confira três:

1. **As referências.** Ela está lendo a coluna que você quis dizer?
2. **Os operadores.** *"No mínimo"* aparece como `>=`, e não como `>`?
3. **As constantes.** O limite está certo, e ele deveria mesmo estar na fórmula?

<!-- unknown since=2026-12 -->
No Excel em português, os nomes das funções também são traduzidos: `IF` aparece como `SE`, `SUM` como `SOMA`
e `XLOOKUP` como `PROCX`.
<!-- /unknown -->

A Microsoft recomenda colocar uma constante numa célula própria e fazer referência a ela, para que um limite
tenha um único lugar onde é lido e alterado.

### Testando uma fórmula

Teste-a em linhas cuja resposta você já conhece:

- uma linha que claramente passa,
- uma que claramente reprova,
- uma **exatamente no limite**,
- uma com uma célula **em branco**.

A maioria das fórmulas erradas falha numa dessas quatro.

## Na prática na In Company

Uma tabela tem dez certificados de material de fornecedores, com uma coluna *Yield strength (MPa)*. A
especificação de compra exige no mínimo 485 MPa. Você pede ao Copilot:

```text
Acrescente uma coluna chamada Verificação do escoamento que diga OK se Yield strength (MPa) atender
ao mínimo da célula J1, e VERIFICAR se não atender ou se a célula estiver em branco.
```

A célula J1 tem `485`, com o rótulo *Minimum yield (MPa)*. O Copilot acrescenta a coluna. Leia a fórmula.
Suponha que uma parte dela seja `[@[Yield strength (MPa)]]>J1`. *Atender ao mínimo* significa `>=`, então um
certificado com exatamente 485 MPa recebe VERIFICAR. Esse erro é cauteloso. Ler a coluna do limite de
resistência no lugar dela marcaria como OK corridas fracas.

Depois teste-a. Digite `485` numa linha de sobra: OK? Apague: VERIFICAR? Experimente um valor que você sabe
que reprova. Depois exclua a linha de teste. *OK* significa que um número atende a um limite, não que o
certificado foi aceito.

## Como usar bem

- **Descreva o resultado, as colunas e o limite** no prompt, pelo nome ({{topic:clarity}}).
- **Mantenha os limites em células próprias, com rótulo**, e peça ao Copilot para fazer referência a elas.
- **Leia a fórmula antes dos resultados**: referências, operadores, constantes.
- **Teste quatro linhas conhecidas**: passa, reprova, no limite, em branco.
- **Peça uma explicação** de qualquer fórmula que você herdar.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Explique uma fórmula herdada.** *Ponto de partida:* a célula selecionada, com o painel em **Somente chat**
(*Chat only*).
<!-- /unknown -->

```text
Explique passo a passo a fórmula da célula selecionada. Diga cada coluna que ela lê, cada constante
que ela usa e o que ela devolve para uma célula em branco.
```

*Confira:* a explicação contra a barra de fórmulas: referências, operadores, constantes.

**Acrescente uma coluna calculada.** *Ponto de partida:* a tabela de certificados, com `485` em J1.

```text
Acrescente uma coluna chamada Margem (MPa) que subtraia o valor da célula J1 de Yield strength (MPa).
Faça referência a J1; não digite o número. Deixe a célula em branco se o valor do escoamento estiver
em branco.
```

*Confira:* 485 dá 0, uma célula em branco continua em branco, e uma linha bate com a sua própria subtração.

**Antes e depois: uma verificação vaga.** *Ponto de partida:* a mesma tabela.

```text
Acrescente uma coluna que marque os certificados ruins.
```

*O que voltou:* uma fórmula que testa *Tensile strength (MPa)* contra `485`, digitado dentro da fórmula.
*Melhorado:*

```text
Acrescente uma coluna chamada Verificação do escoamento que diga OK se Yield strength (MPa) for no
mínimo o valor da célula J1, e VERIFICAR se for menor ou estiver em branco. Faça referência a J1.
```

*Confira:* ela lê a coluna do escoamento, usa `>=` e faz referência a J1. Teste 485 e uma célula em branco.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Um valor exatamente no limite é marcado | `>` onde *no mínimo* pedia `>=` | Leia os operadores; teste um valor no limite |
| Todos os resultados parecem plausíveis, e alguns estão errados | A fórmula lê a coluna errada | Leia as referências; teste uma linha que você conhece |
| O limite mudou e a coluna não | O limite foi digitado dentro da fórmula | Mantenha-o numa célula com rótulo e faça referência a ela |
| Células em branco passam na verificação | A fórmula nunca testou uma célula vazia | Diga o que as células em branco devem dar, e teste uma |
| Uma fórmula sugerida entrou sem ser lida | O preenchimento de fórmulas oferece fórmulas enquanto você digita | Leia-a como qualquer outra fórmula, ou desligue as sugestões |

## Termos-chave

**Fórmula**: um cálculo numa célula, que começa com `=` e é feito de funções, referências, constantes e
operadores.

**Preenchimento de fórmulas** (*formula completion*): o Copilot sugerindo uma fórmula inteira quando você
digita `=`.

**Fórmula por exemplo** (*formula by example*): o Copilot transformando alguns valores de exemplo digitados
numa única fórmula para a coluna.
