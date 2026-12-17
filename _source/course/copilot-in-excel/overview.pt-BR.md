---
title: Copilot no Excel
intro: Ler e dar forma a dados em tabela — o aplicativo com o resultado mais fácil de conferir, e o que altera o seu arquivo por padrão.
source: 5f53a5b0
---
## Para que serve este módulo

O Excel é onde ficam as listas da In Company: leituras, certificados, cronogramas, tudo o que tem uma linha
por item. É também onde as respostas do Copilot são mais fáceis de conferir, porque os dados estão na tela.
Ordene uma coluna e você sabe se o Copilot encontrou a linha certa.

Isso faz do Excel o lugar para praticar o hábito central do curso: tratar uma resposta como uma afirmação e
conferi-la contra a fonte. Ele também tem um risco que os outros aplicativos não têm na mesma medida. O
Copilot no Excel altera a pasta de trabalho por padrão, então um erro pode estar no arquivo antes que você o
tenha lido.

Os cinco módulos de aplicativos têm a mesma forma (perguntar, criar, uma especialidade, limites). A
especialidade do Excel é a fórmula: a coisa mais útil que o Copilot escreve aqui, e a que mais vale a pena
testar.

## Antes de começar

{{module:prompting}} vale para todo pedido deste módulo, principalmente {{topic:clarity}} (diga os nomes das
colunas) e {{topic:fewshot}} (linhas de padrão). {{topic:hallucination}} explica por que toda resposta é
conferida contra as células. {{topic:visibility}} trata de quais documentos de trabalho o Copilot pode usar.

Reserve cerca de 40 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

<!-- unknown since=2026-12 -->
- perguntar ao Copilot sobre uma tabela no modo **Somente chat** (*Chat only*), e conferir a resposta com uma
  ordenação ou um filtro;
<!-- /unknown -->

- montar uma tabela a partir de um conjunto de documentos: primeiro as colunas, duas linhas à mão, depois
  poucos documentos por prompt, cada linha conferida contra a fonte;
- ler uma fórmula que o Copilot escreve, olhando as referências, os operadores e as constantes, e testá-la em
  linhas cuja resposta você conhece;
- manter os limites em células próprias, e não dentro das fórmulas;
- dizer onde o Copilot no Excel exige cuidado (edições diretas, cálculo manual, arquivos com check-out,
  layouts bagunçados, decisões sensíveis) e contornar cada caso.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído. Veja
o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

Um conjunto de documentos conduz o módulo: **dez certificados de material de fornecedores**, um por corrida
de barra para os corpos de válvula XT. Eles viram uma tabela, são questionados, recebem uma verificação do
limite de escoamento contra o mínimo de 485 MPa da especificação de compra e, na última lição, chegam como a
planilha bagunçada de um fornecedor. Só os documentos são usados. Nenhum dado de sistema está envolvido.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. Você pergunta ao Copilot "quais certificados têm limite de escoamento abaixo de 485 MPa?" e ele aponta dois. O que você faz antes de contar a alguém?</summary>

Ordene a coluna *Yield strength (MPa)* e olhe. Leva dez segundos e é toda a vantagem do Excel: a resposta é
sobre dados que estão na sua tela, então você consegue conferi-la diretamente. Se uma terceira linha estiver
abaixo de 485, o Copilot a deixou passar, e você descobriu antes que alguém agisse com base na lista.

<!-- unknown since=2026-12 -->
Pergunte também no modo **Somente chat** (*Chat only*), para que a pergunta não altere a pasta de trabalho.
<!-- /unknown -->

Releia {{topic:excelask}}.
</details>

<details>
<summary>2. Você quer uma tabela com os dez certificados. Por que digitar você mesmo as duas primeiras linhas, se o Copilot poderia fazer as dez?</summary>

Por dois motivos. As linhas mostram ao Copilot a forma a seguir: que valor vai em que coluna, em que unidade.
E digitá-las mostra a você onde cada valor fica num certificado, que é o que conferir as linhas do Copilot vai
exigir. Depois peça poucos certificados por prompt, confira cada lote contra os PDFs dele e diga ao Copilot
para deixar uma célula vazia em vez de chutar quando um valor estiver faltando ou em ksi. Releia
{{topic:excelmake}}.
</details>

<details>
<summary>3. O Copilot acrescenta uma coluna Verificação do escoamento usando a fórmula [@[Yield strength (MPa)]]>J1, em que J1 tem 485. A especificação diz "no mínimo 485 MPa". A coluna está certa?</summary>

Não. *No mínimo* é `>=`, então um certificado com exatamente 485 MPa vai ser marcado como VERIFICAR. Esse erro
pende para o lado da cautela; ler a coluna errada não penderia. Você pega os dois do mesmo jeito: leia as
referências, os operadores e as constantes, e depois teste em quatro linhas que você conhece (passa, reprova,
exatamente no limite, em branco). Manter o limite em J1, e não na fórmula, estava certo. Releia
{{topic:excelformula}}.
</details>

<details>
<summary>4. O Copilot acrescenta uma planilha de resumo ao registro de certificados compartilhado da equipe enquanto você está experimentando algo. Isso é um problema?</summary>

Pode ser.

<!-- unknown since=2026-12 -->
O modo **Editar** (*Edit*) é o padrão e altera o arquivo diretamente. Depois que a alteração é salva, todo
mundo com acesso a vê, inclusive quem estiver editando junto naquele momento. Desfaça-a ou restaure uma versão
anterior. Da próxima vez, trabalhe numa cópia, desligue o **Salvamento Automático** (*AutoSave*) ou use
**Planejar** (*Plan*) ou **Somente chat** (*Chat only*).
<!-- /unknown -->

Releia {{topic:excellimits}}.
</details>

<details>
<summary>5. A planilha de um fornecedor tem uma linha de título mesclada, cabeçalhos na linha 3, uma linha em branco entre as corridas e resistências como "520 MPa". A resposta do Copilot sobre ela parece estranha. Por quê, e o que você faz?</summary>

A Microsoft não documenta como o Copilot no Excel lida com células mescladas, linhas em branco ou números
armazenados como texto, então você não pode contar que ele lê a planilha do jeito que você lê.

<!-- unknown since=2026-12 -->
Copie o arquivo e arrume a cópia: uma linha de cabeçalho, nenhuma linha em branco, unidades nos cabeçalhos e
números nas células, e depois **Formatar como Tabela** (*Format as Table*).
<!-- /unknown -->

Pergunte de novo e confira a resposta com uma ordenação. Se ele marcar uma corrida, leia o certificado.
Aceitar ou rejeitar material não é decisão do Copilot. Releia {{topic:excellimits}}.
</details>
