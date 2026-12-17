---
title: Resumindo uma conversa
source: 4b688547
---
## TL;DR

O Copilot no Outlook resume uma conversa longa com um clique, com citações numeradas que abrem a mensagem
de onde veio cada ponto. Leia o resumo em busca do que foi decidido, do que ainda está em aberto e de quem
deve o quê. Confira cada ponto na citação dele, e leia você mesmo as últimas mensagens.

## Por que isso importa

Ninguém quer ler vinte e três mensagens para encontrar uma decisão. Mas uma conversa (*thread*) é um
diálogo que muda de ideia. A decisão que vale costuma estar perto do fim, e um resumo pode dar a ela o
mesmo peso de tudo o que veio antes.

## Como funciona

### Onde encontrar

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Abra a conversa e selecione **Resumo do Copilot** (*Summary by Copilot*) ou **Resumir** (*Summarize*) no
topo da conversa. O Copilot percorre a conversa em busca dos pontos principais e mostra um resumo acima
das mensagens. No celular, abra a conversa e selecione o ícone do **Copilot** na barra de ferramentas. O
caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

A Microsoft diz que o resumo pode incluir *"citações numeradas que, quando selecionadas, levam você ao
e-mail correspondente na conversa"*. Um ponto sem citação é redação do próprio resumo.

### Anexos

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Para um arquivo PDF, PowerPoint ou Word anexado a uma mensagem, selecione **Resumir um arquivo**
(*Summarize a file*). O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

Se a decisão estiver num anexo, resuma o arquivo ou, melhor ainda, abra-o ({{topic:wordask}}).

### Pedindo o que você precisa

O botão traz os pontos principais que o Copilot escolheu. Leia-os em busca de três coisas:

| Leia em busca de | Por quê |
|---|---|
| **O que foi decidido** | É com base nisso que você vai agir. Confira a citação e as últimas mensagens |
| **O que ainda está em aberto** | Perguntas que ninguém respondeu. Um resumo tende a descartá-las, porque ninguém as repetiu |
| **Quem deve o quê** | Um nome errado é um compromisso que alguém nunca assumiu |

<!-- verified tenant=2026-10 -->
No novo Outlook para Windows e no Outlook na web, o ícone do **Copilot** no cabeçalho de navegação também
abre um painel de chat, onde você pode perguntar com as suas próprias palavras ({{topic:clarity}}).
<!-- /verified -->

<!-- verified tenant=2026-10 -->
As páginas da Microsoft não dizem se o painel de chat lê a conversa que você abriu, nem até que
ponto de uma conversa longa o resumo volta.
<!-- /verified -->

## Na prática na In Company

Três documentos controlados estão com a data de revisão vencida: o `SOP70000114` *Engineering Change
Notification Process*, a `SWI70000318` *Cladding Preparation and Inspection* e a `TDS70000044`, uma folha
de dados técnicos. A conversa do controlador de documentos da In Company sobre eles já chegou a vinte e
três mensagens.

O resumo parece bom:

> *Os responsáveis concordaram que os três documentos serão revisados novamente até o fim do mês. O
> responsável pela SWI observou que a revisão C está em andamento sob a ECN70000042. [1] [2]*

**Decidido.** A citação [1] abre a mensagem 6, em que os responsáveis de fato concordaram em revisar os
três de novo. Mas na mensagem 21 o responsável pela folha de dados propõe outra coisa: a `TDS70000044`
descreve um revestimento que a In Company não compra mais, então ela deve ser retirada, não revisada. A
mensagem 22 concorda. A decisão do resumo está desatualizada.

**Em aberto.** A mensagem 14 perguntou se o `SOP70000114` precisa de uma revisão completa ou só de uma
mudança de data. Ninguém respondeu, e o resumo não menciona isso.

**Quem deve o quê.** A citação [2] confere: a revisão C da `SWI70000318` está com o responsável por ela.

Então a anotação do controlador fica assim: SWI, revisão C em andamento; TDS, proposta para retirada; SOP,
uma pergunta em aberto. As três últimas mensagens mudaram o que o resumo queria dizer.

## Como usar bem

- **Leia o resumo em busca de três coisas**: o que foi decidido, o que está em aberto, quem deve o quê.
- **Abra a citação** por trás de qualquer ponto com base no qual você vai agir.
- **Leia você mesmo as últimas mensagens.**
- **Abra o anexo** quando a decisão estiver num arquivo.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
Estes prompts pressupõem que o painel de chat responde a partir da conversa que você abriu. Se
parecer que não, diga o assunto da conversa, *Documents past their review date*.
<!-- /unknown -->

**O que foi decidido.** *Ponto de partida:* a conversa, com o painel de chat aberto.

```text
Para cada um destes documentos, SOP70000114, SWI70000318 e TDS70000044, qual é a decisão mais recente
nesta conversa? Indique a mensagem de onde ela vem.
```

*Confira:* abra cada mensagem que ele indicar, depois leia as três últimas.

**O que ainda está em aberto.** *Ponto de partida:* a mesma conversa.

```text
Liste todas as perguntas desta conversa que ninguém respondeu, com quem as fez.
```

*Confira:* a mensagem 14 deve estar na lista.

**Antes e depois: um resumo simples.** *Ponto de partida:* a mesma conversa.

```text
Resuma esta conversa.
```

*Resultado:* a nova revisão combinada na mensagem 6, e nada sobre a retirada proposta na mensagem 21.
*Melhorado:*

```text
Resuma esta conversa em três partes: as decisões mais recentes, as perguntas ainda em aberto e quem deve o
quê, até quando. Indique a mensagem por trás de cada ponto.
```

*Confira:* cada decisão nas últimas mensagens, cada nome na mensagem dele.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| A decisão do resumo foi revertida depois | Um resumo pondera a conversa inteira, não a mensagem mais recente | Leia as últimas mensagens antes de agir |
| Falta uma pergunta sem resposta | Ninguém a repetiu, então ela não pareceu importante | Pergunte o que ainda está em aberto, ou procure as perguntas passando os olhos |
| Um ponto que você não encontra em nenhuma mensagem | Sem citação, ou foi deduzido | Abra a citação; se não houver, não confie nele |
| A decisão está no anexo, não no e-mail | O resumo da conversa cobre as mensagens | Use **Resumir um arquivo** (*Summarize a file*), ou abra o arquivo |
<!-- /unknown -->

## Termos-chave

**Conversa** (*thread*): no Outlook, a mensagem original e todas as respostas a ela.

**Citação** (*citation*): um link numerado num resumo do Copilot que abre a mensagem de onde veio um ponto.

**Conversa com responder a todos** (*reply-all thread*): uma conversa em que todos respondem a todos, e é
por isso que ela fica longa e muda de rumo.
