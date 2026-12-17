---
title: Montando uma tabela a partir de documentos
source: fc16c78a
---
## TL;DR

Transformar uma pilha de documentos numa única tabela que dá para ordenar é um trabalho comum. Defina as
colunas primeiro, transforme-as numa tabela do Excel e preencha as primeiras linhas à mão: elas são o padrão
do Copilot e a sua conferência. Depois deixe o Copilot preencher o resto, poucos documentos de cada vez, e
confira cada linha que ele acrescentar contra o documento dela.

## Por que isso importa

Uma tabela montada a partir de documentos vale o que vale a pior linha dela, e nada diz qual é essa linha. Um
valor copiado da linha errada parece igualzinho a um certo. Fixar a forma de antemão mantém cada linha
conferível.

## Como funciona

### Defina as colunas primeiro

Escreva primeiro os cabeçalhos: uma coluna por valor, uma linha por documento e uma coluna que indica a
origem. Coloque a unidade no cabeçalho (*Yield strength (MPa)*) e só o número na célula, para que a coluna
possa ser ordenada e usada em cálculos.

### Transforme-a numa tabela

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Selecione os cabeçalhos e as primeiras linhas, depois selecione **Página Inicial** (*Home*) > **Formatar como
Tabela** (*Format as Table*), escolha um estilo e confirme que **Minha tabela tem cabeçalhos** (*My table has
headers*) está marcado. O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

Uma tabela do Excel dá a cada coluna um controle de ordenação e filtro, e uma fórmula digitada numa célula
preenche a coluna inteira. Você vai conferir as linhas do Copilot com eles.

### Preencha duas linhas à mão

Digite você mesmo os valores dos dois primeiros documentos. Isso dá ao Copilot um padrão ({{topic:fewshot}})
e mostra a você onde cada valor fica no documento.

### Deixe o Copilot preencher o resto

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
O Copilot no Excel consegue usar os seus documentos de trabalho. Use **Selecionar fontes** (*Select sources*)
no campo do chat para ligar **Trabalho** (*Work*). O Copilot então pede que você confirme quais documentos ele
pode usar na resposta. As suas aprovações valem para o chat atual, e um chat novo pergunta de novo. O caminho
foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

<!-- verified tenant=2026-10 -->
A Microsoft não diz com que confiabilidade o Copilot no Excel lê valores de um PDF, e em especial de um
certificado digitalizado, em que os valores fazem parte de uma imagem. Trate cada valor que ele copiar de um
PDF como não conferido.
<!-- /verified -->

<!-- unknown since=2026-12 -->
Peça poucos documentos por prompt, para que um lote ruim continue pequeno. Sem a fonte Trabalho (*Work*), use
o Copilot Chat ({{topic:m365chat}}): um certificado de cada vez, cada valor citado literalmente, e você os
digita.
<!-- /unknown -->

## Na prática na In Company

Você tem dez certificados de material de fornecedores em PDF, um por corrida de barra para os corpos de
válvula XT.

**Colunas:** *Certificate*, *Heat number*, *Grade*, *Yield strength (MPa)*, *Tensile strength (MPa)*,
*Hardness (HBW)*. Transforme-as numa tabela e digite você mesmo os dois primeiros certificados.

<!-- unknown since=2026-12 -->
Depois, no modo **Editar** (*Edit*), com **Trabalho** (*Work*) ligado:
<!-- /unknown -->

```text
Acrescente a esta tabela uma linha para cada um destes certificados: MC-0413, MC-0414 e MC-0415.
Preencha cada coluna do jeito que as linhas 1 e 2 estão preenchidas. Copie cada valor exatamente como
está impresso no certificado. Se um valor não estiver no certificado ou não estiver em MPa, deixe a
célula vazia e diga qual.
```

Aprove os três certificados quando ele pedir, e confira cada célula nova contra o PDF dela antes dos próximos
três. Sessenta valores levam um quarto de hora, muito mais barato do que aceitar a corrida errada.

A última frase faz um trabalho de verdade. Um fornecedor informa a resistência em ksi. Sem ela, o Copilot
poderia converter o valor ou copiá-lo como MPa. Com ela, você recebe uma célula vazia e um aviso.

## Como usar bem

- **Escreva os cabeçalhos antes do primeiro prompt.** As unidades vão no cabeçalho, os números na célula.
- **Preencha você mesmo as primeiras linhas.** Elas são o padrão e a sua conferência.
- **Poucos documentos por prompt.** Confira cada lote antes do próximo.
- **Peça uma célula vazia, não um chute**, sempre que um valor faltar ou estiver em outra unidade.
- **Aprove só os documentos que você quer.** O conteúdo deles pode acabar numa pasta de trabalho
  compartilhada.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Planeje as colunas.** *Ponto de partida:* uma pasta de trabalho vazia, com o painel em **Somente chat**
(*Chat only*).
<!-- /unknown -->

```text
Sugira cabeçalhos de coluna para uma tabela com uma linha por certificado de material de fornecedor:
número do certificado, número da corrida, classe, limite de escoamento, limite de resistência à
tração e dureza. Coloque cada unidade no cabeçalho, não nas células.
```

*Confira:* um valor por coluna, a unidade no cabeçalho de cada número e uma coluna que indica o certificado.

<!-- unknown since=2026-12 -->
**Preencha um lote pequeno.** *Ponto de partida:* a tabela com duas linhas digitadas, o modo **Editar**
(*Edit*) e **Trabalho** (*Work*) ligado.
<!-- /unknown -->

```text
Acrescente uma linha para cada um destes: MC-0416, MC-0417 e MC-0418. Preencha cada coluna do jeito
que as linhas 1 e 2 estão preenchidas. Copie cada valor exatamente como está impresso. Se faltar um
valor, deixe a célula vazia e liste as células vazias.
```

*Confira:* cada célula das três linhas novas contra o PDF dela, antes do próximo lote.

**Antes e depois: coisa demais de uma vez.** *Ponto de partida:* a mesma tabela.

```text
Preencha o resto da tabela a partir dos certificados.
```

*O que voltou:* oito linhas de uma vez, uma delas com uma resistência baixa demais, porque o fornecedor dela
informa em ksi. *Melhorado:*

```text
Acrescente linhas só para MC-0419 e MC-0420. Se uma resistência no certificado não estiver em MPa,
deixe a célula vazia e me diga qual unidade ele usa.
```

*Confira:* as células vazias que ele apontou; converta você mesmo esses valores.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Um valor que está no certificado, mas na coluna errada | Dois valores ficam próximos no documento | Confira cada linha nova contra o documento dela antes de seguir |
| Números que não ordenam nem somam | A célula tem *"520 MPa"*, não *520* | Unidades no cabeçalho, números na célula |
| Uma resistência que parece baixa demais | O certificado dava ksi e o valor foi copiado como MPa | Diga ao Copilot para deixar vazias as outras unidades, e converta-as você mesmo |
| O Copilot não encontra um certificado | Trabalho (*Work*) não está ligado, ou você não aprovou aquele documento | Confira **Selecionar fontes** (*Select sources*) e depois aprove-o |
<!-- /unknown -->

## Termos-chave

**Tabela do Excel**: um intervalo que o Excel trata como um único objeto, com uma linha de cabeçalho, um
controle de ordenação e filtro em cada coluna e fórmulas que preenchem uma coluna inteira.

<!-- unknown since=2026-12 -->
**Fonte Trabalho** (*Work*): a configuração que permite ao Copilot no Excel usar os seus documentos de
trabalho depois que você os aprova.
<!-- /unknown -->

**Linhas de padrão**: as primeiras linhas que você preenche à mão, que mostram a forma ao Copilot e dão a você
uma conferência.
