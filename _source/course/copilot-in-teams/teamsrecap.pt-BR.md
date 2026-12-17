---
title: Recapitulação da reunião e itens de ação
source: 93c9e6df
---
## TL;DR

<!-- unknown since=2026-12 -->
Depois de uma reunião gravada ou transcrita, a **Recapitulação** (*Recap*) dela reúne a transcrição,
anotações geradas por IA e tarefas de acompanhamento, além dos momentos em que o seu nome apareceu. Para a
maioria das pessoas, é o recurso mais útil do Copilot, e o mais caro quando está errado: uma tarefa com o
nome errado é um compromisso que aquela pessoa nunca assumiu. Confira cada tarefa na transcrição antes de
repassar as anotações.
<!-- /unknown -->

## Por que isso importa

Depois de uma reunião, cada um se lembra de uma versão um pouco diferente de quem concordou com o quê. Uma
recapitulação resolve isso, se estiver certa. A Microsoft diz com todas as letras que o conteúdo da
recapitulação *"se baseia na transcrição do evento"* e *"pode ser impreciso, incompleto ou inadequado"*. A
recapitulação só é tão boa quanto a transcrição por baixo dela, e deixa essa transcrição escondida a um
clique de distância.

## Como funciona

### Onde encontrar

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Depois da reunião, abra o chat da reunião e selecione a guia **Recapitulação** (*Recap*), ou **Exibir
recapitulação** (*View recap*) na miniatura da reunião. A recapitulação tem guias que incluem **Gravação**
(*Recording*), **Transcrição** (*Transcript*), **Anotações de IA** (*AI notes*: anotações e tarefas de
acompanhamento), **Menções** (*Mentions*: onde o seu nome foi falado), **Locutores** (*Speakers*: quem
falou quando) e **Capítulos** (*Chapters*). O caminho foi conferido na interface em inglês; os nomes em
português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### Do que ela precisa

| Precisa de | Porque |
|---|---|
| **Gravação ou transcrição** | A Microsoft: as recapitulações *"ficam disponíveis depois de eventos do Teams… que foram gravados ou transcritos"* |
| **Uma reunião de mais de cinco minutos** | Para as anotações geradas por IA |
| **Um convite** | *"As pessoas da sua organização podem acessar a recapitulação inteligente de um evento se tiverem sido convidadas"* |

Sem transcrição, sem recapitulação. Quem liga a transcrição é assunto de {{topic:teamslimits}}.

As anotações e tarefas de IA não duram para sempre: a Microsoft diz que elas *"vão expirar de acordo com as
políticas da sua organização"*. Copie as tarefas para um lugar permanente.

### Perguntando sobre a reunião

<!-- unknown since=2026-12 -->
Você também pode perguntar ao Copilot sobre a reunião, a partir do chat da reunião ou da guia
**Recapitulação** (*Recap*), com as suas próprias palavras. Os exemplos da Microsoft incluem *"Que ideias foram
discutidas?"* e *"Onde discordamos sobre este assunto?"* Depois da reunião, o Copilot responde a partir da
transcrição e do chat da reunião.
<!-- /unknown -->

### Conferindo uma tarefa

<!-- unknown since=2026-12 -->
Confira uma tarefa com a visualização **Locutores** (*Speakers*) e com os nomes e registros de horário da
transcrição. Encontre o momento em que a tarefa foi combinada. Leia quem disse *"eu faço"*, não só quem
levantou o assunto.
<!-- /unknown -->

## Na prática na In Company

Uma revisão de projeto transcrita percorre a revisão C da `SWI70000318`, *Cladding Preparation and
Inspection*: a nova inspeção por ultrassom antes do revestimento e o limite de porosidade mais rigoroso.

<!-- unknown since=2026-12 -->
Depois, o engenheiro de qualidade que organizou a reunião abre **Recapitulação** (*Recap*) > **Anotações de
IA** (*AI notes*).
<!-- /unknown -->

As tarefas de acompanhamento dizem:

> - *Líder de END providenciar a qualificação do inspetor de ultrassom para a célula de revestimento.*
> - *Engenheiro de qualidade atualizar a seção 5 da SWI70000318 com o limite de porosidade revisado.*
> - *Supervisor de revestimento confirmar quais furos XT da fila ainda seguem a revisão B.*

Antes de repassá-las, o engenheiro confere cada uma na transcrição.

A primeira está errada. Em 34:10, o líder de END diz *"alguém precisa resolver a qualificação de UT daquela
célula"*. Em 34:25, o supervisor de revestimento diz *"deixa comigo, é o meu pessoal"*. A recapitulação deu
a tarefa a quem levantou o assunto.

A segunda e a terceira conferem. O engenheiro corrige a primeira, coloca as três tarefas no chat da reunião
com os nomes certos e pede a cada responsável que responda *"de acordo"*. Sem a recapitulação, não haveria
lista; sem a conferência, a qualificação ficaria esperando por alguém que não sabe que ela é sua.

<!-- verified tenant=2026-10 -->
As páginas da Microsoft não dizem se as anotações e tarefas geradas por IA podem ser editadas na própria
recapitulação.
<!-- /verified -->

## Como usar bem

- **Confira cada tarefa** na transcrição antes de repassá-la.
- **Procure quem concordou**, não quem levantou o assunto.
- **Publique as tarefas corrigidas** onde os responsáveis possam confirmá-las.
- **Faça a pergunta que você tem**, em vez de ler um resumo geral.
- **Garanta que a reunião seja transcrita** se você for precisar da recapitulação ({{topic:teamslimits}}).

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Uma decisão e o responsável por ela.** *Ponto de partida:* a guia **Recapitulação** (*Recap*) da
reunião.
<!-- /unknown -->

```text
O que decidimos sobre o limite de porosidade da seção 5 da SWI70000318, e quem disse que atualizaria o
documento?
```

*Confira:* encontre esse momento na transcrição e leia quem disse *"eu faço"*.

**Onde as pessoas discordaram.** *Ponto de partida:* o chat da reunião.

```text
Onde discordamos sobre a revisão C da SWI70000318, e cada ponto foi resolvido antes de a reunião
terminar?
```

*Confira:* leia você mesmo esses trechos da transcrição.

<!-- unknown since=2026-12 -->
**Antes e depois: um resumo geral.** *Ponto de partida:* a guia **Recapitulação** (*Recap*).
<!-- /unknown -->

```text
Resuma a reunião.
```

*Resultado:* um resumo razoável, com a tarefa da qualificação no nome do líder de END, que só levantou o
assunto. *Melhorado:*

```text
Quem concordou em providenciar a qualificação do inspetor de ultrassom para a célula de revestimento? Cite
literalmente o que a pessoa disse e informe o horário.
```

*Confira:* a transcrição nesse horário. Aqui é 34:25, o supervisor de revestimento.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma tarefa com o nome errado | A recapitulação a ligou a quem levantou o assunto | Encontre o momento na transcrição e corrija |
| Nenhuma recapitulação | A reunião não foi gravada nem transcrita | Escreva você mesmo as anotações, e transcreva da próxima vez |
| Nenhuma anotação de IA para uma reunião curta | As anotações de IA precisam de uma reunião de mais de cinco minutos | Escreva-as; a reunião foi curta |
| Um colega não consegue abrir a recapitulação | Ele não foi convidado | Compartilhe as anotações corrigidas no chat |

## Termos-chave

<!-- unknown since=2026-12 -->
**Recapitulação** (*Recap*): a página depois de uma reunião do Teams que reúne a gravação, a transcrição, as
anotações e as tarefas dela.

**Anotações de IA** (*AI notes*): as anotações e tarefas de acompanhamento que o Copilot gera a partir da
transcrição.
<!-- /unknown -->

**Transcrição** (*transcript*): o registro escrito do que foi dito, com o nome de cada pessoa que falou e um
registro de horário.

**Tarefa de acompanhamento** (*follow-up task*): uma ação com a qual, segundo a recapitulação,
alguém concordou. Trate-a como uma afirmação a conferir.
