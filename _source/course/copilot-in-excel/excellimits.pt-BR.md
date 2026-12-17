---
title: Onde o Copilot no Excel deixa a desejar
source: a198b127
---
## TL;DR

O modo padrão do Copilot no Excel **altera a sua pasta de trabalho diretamente**, e num arquivo compartilhado
os outros veem as alterações. A Microsoft diz que ele erra e não deve ser usado para decisões sensíveis. Há
arquivos em que ele não trabalha, e não está documentado como ele lida com layouts bagunçados. Mantenha as
planilhas arrumadas, trabalhe numa cópia quando isso importar e decida você mesmo.

## Por que isso importa

No modo padrão do Excel, o Copilot age primeiro: acrescenta planilhas, preenche colunas, reformata
intervalos. Um erro pode estar no arquivo, diante dos colegas, antes que você o tenha lido. E os resultados de
uma planilha bagunçada não vêm marcados como pouco confiáveis.

## Como funciona

### Ele edita o arquivo

<!-- unknown since=2026-12 -->
O modo **Editar** (*Edit*) é o padrão.
<!-- /unknown -->

Depois que as alterações do Copilot são salvas, **qualquer pessoa com acesso ao arquivo as vê**, inclusive
quem está editando junto com você. Você pode desfazer, ou restaurar uma versão anterior.

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
O Copilot no Excel funciona com o Salvamento Automático ligado ou desligado. Para experimentar algo sem
salvá-lo na pasta de trabalho, desligue antes o **Salvamento Automático** (*AutoSave*). Use o modo
**Planejar** (*Plan*) para ver as etapas antes que qualquer coisa mude, e **Somente chat** (*Chat only*)
quando não quiser nenhuma alteração. O caminho foi conferido na interface em inglês; os nomes em português,
ainda não.
<!-- /unknown -->
<!-- /verified -->

### Ele pode errar, com fluência

As perguntas frequentes da Microsoft dizem que o Copilot *"às vezes pode cometer erros, interpretar mal as
informações ou produzir resultados imprecisos"*, que ele se explica com fluência mesmo quando está errado, e
que deve ser evitado *"para decisões em áreas sensíveis, como finanças, questões jurídicas ou médicas."*
Aceitar material entra nessa lista. O Copilot consegue ordenar, contar e marcar; quem assina decide.

### Arquivos em que ele não trabalha

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
- **Cálculo definido como manual.** O Copilot só edita quando as **Opções de Cálculo** (*Calculation
  Options*) estão em **Automático** (*Automatic*).
- **Um arquivo com check-out no SharePoint.** Você recebe *"Estado de arquivo sem suporte"* (*Unsupported
  file state*). Faça o check-in do arquivo de novo, ou abra-o no Excel para a web. Se um site exige check-out
  para edição, o Copilot no Excel para desktop não trabalha nos arquivos dele.
- **Um formato sem suporte**, como o Strict Open XML. Salve como uma **Pasta de Trabalho do Excel** (*Excel
  Workbook*) comum (`.xlsx`).

O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### Layouts bagunçados

<!-- verified tenant=2026-10 -->
As páginas da Microsoft sobre o Copilot no Excel não dizem como ele lida com **células mescladas**, **linhas
em branco** no meio dos dados, **várias tabelas numa planilha** ou **números armazenados como texto**. Não
suponha que ele lê uma planilha assim do jeito que você lê.
<!-- /verified -->

Dizer os nomes das colunas dá resultados melhores, segundo a Microsoft, e uma coluna precisa de um cabeçalho
para ter nome. Uma planilha arrumada mantém o trabalho do Copilot conferível.

### Idioma

A Microsoft diz que o Copilot no Excel foi treinado principalmente com fontes em inglês e pode se sair pior
quando o prompt **ou os dados** estão em outro idioma.

## Na prática na In Company

Um fornecedor envia uma planilha-resumo com os certificados de material dele. A primeira linha é um título
mesclado. Os cabeçalhos estão na linha 3. Há uma linha em branco entre as corridas, e as resistências aparecem
como *"520 MPa"*.

<!-- unknown since=2026-12 -->
Antes de perguntar qualquer coisa, **copie-a** e trabalhe na sua cópia. **Arrume-a**: uma linha de
cabeçalho, sem título nem linhas em branco, unidades nos cabeçalhos e números nas células, e depois
**Formatar como Tabela** (*Format as Table*) (os prompts abaixo ajudam). Se o Copilot se recusar a editar,
**confira a configuração de cálculo**.

Depois faça a sua pergunta no modo Somente chat (*Chat only*) e confira a resposta ordenando a coluna.
<!-- /unknown -->

Uma corrida marcada é um motivo para ler o certificado, não uma rejeição.

## Como usar bem

<!-- unknown since=2026-12 -->
- **Trabalhe numa cópia** de uma pasta de trabalho compartilhada ou importante, ou desligue antes o
  **Salvamento Automático** (*AutoSave*).
- **Use Planejar** (*Plan*) **ou Somente chat** (*Chat only*) quando não tiver certeza do que deve mudar.
<!-- /unknown -->

- **Arrume antes de perguntar.**
- **Leia cada alteração** antes de salvá-la.
- **Deixe as decisões com as pessoas.** O Copilot marca; alguém que responde por isso decide.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**O modo Editar age primeiro.** *Ponto de partida:* a sua cópia da planilha do fornecedor, com o painel em
**Planejar** (*Plan*).
<!-- /unknown -->

```text
Planeje como você removeria a linha de título mesclada e as linhas em branco desta planilha. Liste
cada etapa e as linhas que ela afeta. Não altere nada ainda.
```

*Confira:* cada etapa aponta linhas que você consegue ver, e nada na planilha mudou ainda.

<!-- unknown since=2026-12 -->
**Números como texto.** *Ponto de partida:* a mesma cópia, no modo **Editar** (*Edit*), com o
**Salvamento Automático** (*AutoSave*) desligado.
<!-- /unknown -->

```text
Nas colunas Yield strength e Tensile strength, remova o texto " MPa" de todas as células para que
fique só o número, e acrescente (MPa) a cada cabeçalho. Não altere nenhuma outra coluna.
```

*Confira:* as colunas são ordenadas como números; compare três células com o original.

<!-- unknown since=2026-12 -->
**Antes e depois: uma decisão.** *Ponto de partida:* a tabela arrumada, no modo **Somente chat**
(*Chat only*).
<!-- /unknown -->

```text
Quais destas corridas devemos rejeitar?
```

*O que voltou:* duas corridas listadas *"para rejeitar"*, escritas como uma decisão. *Melhorado:*

```text
Quais corridas têm Yield strength (MPa) abaixo de 485? Liste cada uma com o número do certificado.
Não recomende aceitar nem rejeitar nenhuma delas.
```

*Confira:* ordene a coluna e depois leia você mesmo esses certificados. A decisão continua com quem aprova.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Os colegas veem alterações que você não quis fazer | O modo Editar (*Edit*) alterou um arquivo compartilhado, e ele foi salvo | Desfaça ou restaure uma versão anterior; da próxima vez, trabalhe numa cópia |
| O Copilot não edita a pasta de trabalho | O cálculo está definido como manual | Defina as **Opções de Cálculo** (*Calculation Options*) como **Automático** (*Automatic*) |
| *"Estado de arquivo sem suporte"* (*Unsupported file state*) | O arquivo está com check-out, ou num formato antigo | Faça o check-in, use o Excel para a web, ou salve como `.xlsx` |
| Resultados estranhos numa planilha de fornecedor | Células mescladas, linhas em branco ou números como texto, que a Microsoft não documenta | Arrume-a numa única tabela e pergunte de novo |
| Uma resposta confiante usada numa decisão de aceitação | A decisão foi entregue ao Copilot | Use a resposta para encontrar linhas; decida contra o requisito |
<!-- /unknown -->

## Termos-chave

<!-- unknown since=2026-12 -->
**Modo Editar** (*Edit*): o modo padrão, em que o Copilot altera a pasta de trabalho diretamente.

**Opções de Cálculo** (*Calculation Options*): a configuração do Excel que define quando as fórmulas são
recalculadas. O Copilot só edita quando ela está em Automático (*Automatic*).
<!-- /unknown -->

**Planilha arrumada**: uma tabela, uma linha de cabeçalho, um tipo de valor por coluna, nenhuma linha em
branco.
