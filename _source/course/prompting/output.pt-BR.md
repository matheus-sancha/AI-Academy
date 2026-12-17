---
title: Formatos de saída
source: bcc9f80f
---
## TL;DR

Diga exatamente que formato a resposta deve ter: uma lista com marcadores, uma tabela com colunas nomeadas,
títulos fixos, um parágrafo, um e-mail pronto para enviar. Um formato definido torna a resposta utilizável
sem edição. Também torna uma resposta errada mais fácil de perceber, porque uma coluna faltando salta aos
olhos de um jeito que uma frase faltando não salta. Peça um lugar para o *"não informado"* e uma citação por
afirmação, e o formato começa a conferir a resposta por você.

## Por que isso importa

Boa parte do tempo gasto com uma resposta do Copilot vai em reformatá-la: de parágrafo para tópicos, de
texto corrido para tabela. Pedir o formato logo de início evita isso.

O motivo maior é a conferência. Um parágrafo pode deixar algo de fora sem que se perceba. Uma tabela com uma
coluna *Status* não pode: a célula diz alguma coisa ou fica visivelmente vazia. As orientações da Microsoft
acrescentam que especificar a estrutura da saída pode afetar bastante a qualidade dos resultados, não só a
aparência deles.

## Como funciona

Os formatos que vale a pena conhecer pelo nome:

| Formato | Use quando |
|---|---|
| **Lista com marcadores** | Os pontos são separados e a ordem pouco importa |
| **Lista numerada** | A ordem importa: etapas, prioridades |
| **Tabela com colunas nomeadas** | Você está comparando várias coisas nos mesmos pontos |
| **Títulos fixos** | Toda resposta desse tipo deve vir organizada do mesmo jeito |
| **Um parágrafo de N palavras** | Vai ser lido de passagem, ou colado em algum lugar |
| **Um e-mail ou uma mensagem prontos** | Vai direto para alguém. Diga quem é o destinatário e qual é o tom |

Três refinamentos fazem um formato servir para mais do que ficar arrumado:

1. **Dê nome a cada coluna ou título.** *"Uma tabela"* deixa as colunas por conta do Copilot. *"Uma tabela
   com as colunas QN, unidade, operação, defeito, status"* não deixa.
2. **Dê um lugar às lacunas.** Um título *Não informado*, ou a instrução *"escreva 'não informado' em
   qualquer célula que a fonte não sustente"*. Sem isso, um formato com dez células tende a receber dez
   respostas.
3. **Peça citações, perto da afirmação.** Segundo as orientações da Microsoft, pedir citações torna mais
   provável que as afirmações sejam fundamentadas, porque uma afirmação errada agora também precisa de uma
   citação errada, e uma citação ao lado da afirmação funciona melhor do que uma lista no final. No
   Copilot, as citações de arquivos que ele encontrou são links que você pode abrir. Para texto colado,
   peça que ele cite literalmente a frase que usou.

Um formato que a fonte não consegue preencher convida à invenção: peça uma coluna para a qual a QN não tem
informação, e você está pedindo que ela seja preenchida.

## Na prática na In Company

**Uma QN, títulos fixos.** O resumo da notificação de qualidade `300001234` vai sempre para os mesmos
líderes de equipe, então dê a ele sempre os mesmos títulos:

> Use exatamente estes títulos: **Encontrado**, **Onde**, **Feito até agora**, **Ainda em aberto**, **Não
> informado**. Uma linha em cada um. Coloque em *Não informado* tudo o que a QN não cobre.

As pessoas aprendem a ler *Não informado* primeiro. Quando ele diz *"causa; disposição; data de
liberação"*, os líderes de equipe sabem o que não perguntar.

**Várias QNs, uma tabela.** Uma semana depois, você tem a `300001234`, a `300001211` e a `300001219`, todas
sobre porosidade no revestimento por solda, e a pergunta é se elas são o mesmo problema:

> Coloque as três QNs abaixo numa única tabela, uma linha por QN, com estas colunas: **QN**, **Unidade**,
> **Operação**, **O que foi encontrado**, **Status**, **Frase de origem**. Em *Frase de origem*, cite
> literalmente a frase daquela QN em que cada linha se baseia. Escreva "não informado" em qualquer célula que
> a QN da linha não sustente.

A coluna *Frase de origem* torna isso conferível em um minuto. Se o *O que foi encontrado* de uma linha não
bate com a citação dela, essa linha está errada. E uma célula *não informado* não é uma falha: você aprendeu
algo sobre aquela QN.

> [!TIP]
> Se você vai colar o resultado em algum lugar, peça o formato desse destino: *"como uma mensagem no Teams
> de até 50 palavras"*, *"como uma tabela que eu possa colar no Excel"*. Reformatar depois é por onde os
> erros entram.

## Como usar bem

- **Diga o formato e cada parte dele**: colunas, títulos, número de palavras.
- **Escolha o formato pela conferência que você vai fazer**: uma tabela para comparar, títulos para ver o
  que falta.
- **Sempre dê um lugar às lacunas.**
- **Peça uma citação literal ou uma referência por afirmação** quando você for agir com base na resposta.
- **Mostre** quando dizer o nome não bastar. Um exemplo do layout corrige a maior parte dos desvios
  ({{topic:fewshot}}).

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Todas as células estão preenchidas, algumas com coisas que a fonte não diz | Nenhum lugar para as lacunas | Acrescente *"escreva 'não informado'"*, ou um título *Não informado* |
| O formato se desvia depois das primeiras respostas | O pedido ficou muito para trás num chat longo | Repita-o; comece um chat novo para cada tarefa ({{topic:context}}) |
| Você sempre recebe tópicos, peça o que pedir | Uma instrução personalizada define o formato ({{topic:anatomy}}) | Sobreponha-a na mensagem, ou mude a configuração |
| Uma tabela caprichada que está errada numa linha | Um formato arrumado parece confiável | Acrescente uma coluna de origem e confira algumas linhas por amostragem contra ela |

## Termos-chave

**Formato de saída** (*output format*): o formato que você pede que a resposta tenha.

**Títulos fixos**: as mesmas seções nomeadas, na mesma ordem, todas as vezes.

**Coluna de origem**: uma coluna que cita literalmente o trecho em que cada linha se baseia, para que cada
linha possa ser conferida.
