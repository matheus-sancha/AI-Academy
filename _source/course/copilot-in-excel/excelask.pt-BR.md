---
title: Perguntando sobre uma tabela
source: 2ebba6b4
---
## TL;DR

O Copilot no Excel responde a perguntas sobre a pasta de trabalho à sua frente: quais linhas se destacam, como
um grupo se compara com outro, quanto soma uma coluna. Como a resposta é sobre dados que você consegue ver, o
Excel é o lugar mais fácil para flagrar o Copilot errando.

<!-- unknown since=2026-12 -->
Pergunte no modo **Somente chat** (*Chat only*), diga os nomes das colunas e confira a resposta contra as
células antes de repeti-la.
<!-- /unknown -->

## Por que isso importa

No Excel, você confere uma resposta em segundos: ordene a coluna, olhe a célula. Isso faz do Excel o melhor
lugar para criar o hábito central do curso, tratar uma resposta como uma afirmação a conferir contra a fonte
({{topic:hallucination}}). Uma resposta que aponta a linha errada se lê com a mesma confiança de uma que
aponta a linha certa.

## Como funciona

### Onde encontrá-lo, e que modo usar

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Selecione o ícone do **Copilot** no canto inferior direito do Excel. O painel abre num de três modos:

- **Editar** (*Edit*, o padrão) altera a pasta de trabalho diretamente para fazer o que você pede.
- **Planejar** (*Plan*) propõe as etapas primeiro, para você revisá-las antes que qualquer coisa mude.
- **Somente chat** (*Chat only*) analisa os dados e responde no painel, sem alterar a pasta de trabalho.

No celular, o Copilot no Excel pode oferecer só o modo **Chat**. O caminho foi conferido na interface em
inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

<!-- unknown since=2026-12 -->
Para uma pergunta, use **Somente chat** (*Chat only*). No modo Editar (*Edit*), uma pergunta pode voltar como
uma planilha nova, uma coluna nova ou um intervalo reformatado.
<!-- /unknown -->

### Com o que ele responde

A Microsoft lista as formas que uma resposta pode ter: um **resumo**, uma **tendência**, um **valor atípico**,
um **gráfico** ou uma **tabela dinâmica** (*PivotTable*). Diga qual você quer. Para colunas de texto livre,
como observações de inspeção, ele consegue resumir os temas, e você pode passar o mouse sobre o pequeno número
sobrescrito na resposta para ver quais linhas ele usou.

As dicas da Microsoft: **seja específico** e **diga os nomes das colunas**, porque isso dá resultados mais
precisos. Comece amplo e depois refine com continuações ({{topic:iterate}}).

### Três tipos de pergunta

| Você pede | Você recebe | Como conferir |
|---|---|---|
| **Encontrar:** *"Qual corrida tem o menor limite de escoamento?"* | Uma linha | Ordene você mesmo a coluna |
| **Comparar:** *"Limite de resistência à tração médio por fornecedor"* | Um resumo ou uma tabela dinâmica | Filtre um fornecedor e olhe a barra de status |
| **Julgar:** *"Algum destes é inaceitável?"* | Um veredicto | O mais fraco. Peça que ele liste as linhas e decida você contra o requisito |

## Na prática na In Company

Uma planilha tem uma linha para cada um de dez certificados de material de fornecedores. As colunas são
*Certificate*, *Heat number*, *Grade*, *Yield strength (MPa)*, *Tensile strength (MPa)* e *Hardness (HBW)*. A
especificação de compra exige um limite de escoamento mínimo de 485 MPa.

<!-- unknown since=2026-12 -->
No modo **Somente chat** (*Chat only*), faça a pergunta específica:
<!-- /unknown -->

```text
Usando a coluna Yield strength (MPa), liste todos os certificados cujo valor está abaixo de 495, com o
número da corrida, do menor para o maior.
```

O Copilot lista duas linhas. Agora ordene *Yield strength (MPa)* em ordem crescente e olhe o topo da
planilha. Se uma terceira linha estiver em 490 e o Copilot a deixou passar, você descobriu em dez segundos,
antes de encaminhar a lista.

Depois faça a pergunta de julgamento com cuidado:

```text
Quais certificados têm limite de escoamento abaixo de 485 MPa? Diga quais são as linhas. Não diga se eles
são aceitáveis.
```

A última frase importa. A aceitação depende da especificação, do certificado e de quem aprova o material
recebido. O Copilot encontra a linha; você decide.

## Como usar bem

<!-- unknown since=2026-12 -->
- **Use Somente chat** (*Chat only*) **para perguntas.** Mude para Editar (*Edit*) só quando quiser que a
  pasta de trabalho seja alterada.
<!-- /unknown -->

- **Diga os nomes das colunas**, exatamente como estão nos cabeçalhos.
- **Peça linhas, não veredictos.** *"Liste os certificados abaixo de…"* dá para conferir; *"estes estão
  OK?"* não.
- **Peça a forma que você quer**: uma lista, um gráfico, uma tabela dinâmica.
- **Confira cada número contra as células** com uma ordenação, um filtro ou a barra de status.
- **Continue a conversa**: *"Agora só a classe TK-A"* parte da última resposta.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Encontre uma linha.** *Ponto de partida:* a tabela de certificados, com o painel em **Somente chat**
(*Chat only*).
<!-- /unknown -->

```text
Usando a coluna Hardness (HBW), liste os três certificados com a maior dureza, com o número da
corrida, do maior para o menor.
```

*Confira:* ordene *Hardness (HBW)* do maior para o menor e compare as três primeiras linhas.

**Compare grupos.** *Ponto de partida:* a mesma tabela.

```text
Para cada valor da coluna Grade, dê o número de certificados e a média de Tensile strength (MPa), como uma tabela
curta no painel.
```

*Confira:* filtre uma classe, selecione as células de limite de resistência à tração dela e compare a contagem e a
média na barra de status.

**Antes e depois: uma pergunta ampla.** *Ponto de partida:* a mesma tabela.

```text
Resuma estes dados.
```

*Resultado:* um parágrafo sobre cada coluna, com médias de que ninguém precisava e nenhuma linha apontada.
*Melhorado:*

```text
Usando só as colunas Yield strength (MPa) e Grade, qual classe tem o menor limite de escoamento
médio? Mostre a média de cada classe.
```

*Confira:* filtre cada classe e leia a média dela na barra de status.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Uma pergunta acrescentou uma planilha ou reformatou os dados | O painel estava no modo Editar (*Edit*) | Desfaça e mude para **Somente chat** (*Chat only*) |
| A resposta usou a coluna errada | Dois cabeçalhos eram parecidos e o prompt não disse qual | Diga o nome da coluna exatamente como está no cabeçalho |
| Uma lista quase certa | Nada no Excel obriga a resposta a bater com a planilha | Ordene ou filtre a coluna e compare |
| *"Estes certificados são aceitáveis"* | Você pediu que ele julgasse | Peça as linhas; aplique você mesmo o requisito |
| Uma resposta longa e genérica | A pergunta era ampla | Diga os nomes das colunas e a comparação que você quer |
<!-- /unknown -->

## Termos-chave

<!-- unknown since=2026-12 -->
**Somente chat** (*Chat only*): o modo do Copilot no Excel que responde no painel sem alterar a pasta de
trabalho.

**Modo Editar** (*Edit*): o modo padrão, em que o Copilot altera a pasta de trabalho para atender a um pedido.
<!-- /unknown -->

**Insight**: a resposta do Copilot sobre os seus dados, como um resumo, uma tendência, um valor atípico, um
gráfico ou uma tabela dinâmica.
