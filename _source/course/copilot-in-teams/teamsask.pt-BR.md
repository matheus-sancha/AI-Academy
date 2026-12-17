---
title: Colocando em dia um chat ou canal
source: 1b440e2b
---
## TL;DR

<!-- unknown since=2026-12 -->
O Copilot no Teams pode dizer a que ponto chegou um chat longo ou uma conversa de canal, com **Fontes**
(*Sources*) que abrem as mensagens por trás de cada ponto. Pergunte o que foi decidido e o que ainda está em
aberto, depois abra essas mensagens antes de agir. Dois limites pegam as pessoas de surpresa: por padrão, o
Copilot só lê os últimos 30 dias, e ele não consegue ler arquivos, imagens nem componentes do Loop
compartilhados na conversa.
<!-- /unknown -->

## Por que isso importa

Uma conversa de canal sobre uma mudança pode durar semanas enquanto você está ocupado com outra coisa.
Voltar por sessenta respostas atrás de uma decisão é lento. O Copilot é mais rápido, mas lê menos do que a
conversa inteira, a menos que você diga o contrário.

## Como funciona

### Onde encontrar

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Num chat, selecione **Abrir o Copilot** (*Open Copilot*) no canto superior direito. Escolha um prompt
sugerido (**Mostrar mais**, *Show more*, lista outros) ou digite o seu, depois selecione **Enviar**
(*Send*). Num canal, abra primeiro as respostas da publicação. Nessa visualização, selecione **Abrir o
Copilot**. Para uma única conversa longa, também existe **Mais ações** (*More actions*) > **Resumir
conversa** (*Summarize thread*). A opção aparece quando a conversa tem pelo menos 1.000 caracteres de
texto. O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

Os prompts sugeridos pela Microsoft incluem *"Resuma o que eu perdi"*, *"O que [membro] disse?"* e *"Quais
links foram compartilhados?"*. As perguntas frequentes dela dizem que o Copilot pode ajudar você a
*"entender perguntas em aberto, decisões tomadas e mais"*. Esse é o enquadramento útil: peça decisões e
perguntas em aberto, não um relato.

### O que ele lê

A Microsoft indica dois limites:

| Limite | O que isso significa para você |
|---|---|
| **30 dias por padrão** | O Copilot lê as mensagens dos últimos 30 dias, contados para trás a partir da mensagem mais recente, *"a menos que você especifique outra coisa"* |
| **Só texto** | Ele *"não consegue resumir imagens, componentes do Loop nem arquivos compartilhados no chat"* |

Então uma decisão tomada cinco semanas atrás, ou escrita num arquivo anexado, não está na resposta. Informe
o período no prompt e abra você mesmo os arquivos compartilhados ({{topic:wordask}}).

### Fontes

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
As respostas do Copilot listam **Fontes** (*Sources*), que levam às mensagens de onde veio um ponto. O
caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

Elas tornam a resposta conferível, como as citações num resumo do Outlook ({{topic:mailask}}). Um ponto sem
fonte é redação do próprio Copilot.

## Na prática na In Company

A `ECN70000042` está liberada, mas ainda aguarda a revisão C da `SWI70000318`, *Cladding Preparation and
Inspection*. A revisão C acrescenta uma inspeção por ultrassom antes do revestimento (seção 4) e deixa mais
rigoroso o limite de porosidade (seção 5). O canal da equipe de engenharia de manufatura tem uma conversa
sobre o assunto: umas sessenta respostas ao longo de seis semanas. Um engenheiro de qualidade que voltou de
licença a abre, abre o Copilot e pergunta:

```text
O que foi decidido sobre a revisão C da SWI70000318, e o que ainda está em aberto?
```

Dois pontos da resposta chamam a atenção:

> *O limite de porosidade da seção 5 ainda está em discussão. O rascunho da revisão C foi compartilhado para
> revisão.*

**"Ainda está em discussão."** As fontes dele abrem respostas das últimas três semanas, em que as pessoas
mencionam o limite. Mas o limite foi acordado cinco semanas atrás, numa resposta que o Copilot nunca leu.
Trinta dias para trás a partir da última mensagem não chegam até ela. O engenheiro pergunta de novo,
informando o período:

```text
Leia a conversa inteira desde que a ECN foi liberada. O que foi decidido sobre o limite de porosidade, e
quando?
```

Desta vez o acordo aparece, com a fonte dele.

**"Compartilhado para revisão."** O rascunho é um arquivo do Word publicado na conversa. O Copilot consegue
dizer que ele existe, não o que ele diz. O engenheiro abre o arquivo e confere a seção 5 nele.

O que sobra é a verdadeira pergunta em aberto, perto do fim da conversa: quem vai fazer a inspeção por
ultrassom antes do revestimento? Ninguém respondeu. Colocar tudo em dia levou dez minutos, não uma hora.

## Como usar bem

- **Peça decisões e perguntas em aberto**, não tudo o que foi dito.
- **Informe o período** quando a conversa tiver mais de um mês.
- **Abra as fontes** por trás de qualquer ponto com base no qual você vai agir.
- **Abra você mesmo os arquivos compartilhados.** O Copilot não consegue lê-los.
- **Leia as últimas respostas.**

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**O que ainda está em aberto.** *Ponto de partida:* as respostas da conversa, com **Abrir o Copilot**
(*Open Copilot*).
<!-- /unknown -->

```text
Leia esta conversa inteira desde que a ECN70000042 foi liberada. Quais perguntas ainda não têm resposta?
Para cada uma, diga quem a fez e quando.
```

*Confira:* abra as fontes, depois leia as últimas respostas.

**O que foi compartilhado.** *Ponto de partida:* a mesma conversa.

```text
Quais links e arquivos foram compartilhados nesta conversa, e qual resposta compartilhou cada um?
```

*Confira:* abra você mesmo cada arquivo. A resposta pode dar o nome de um arquivo, não lê-lo.

**Antes e depois: um arquivo compartilhado.** *Ponto de partida:* a mesma conversa.

```text
O que o rascunho da revisão C diz sobre o limite de porosidade?
```

*Resultado:* que um rascunho foi compartilhado para revisão, e nada dele. *Melhorado*, com o rascunho
aberto no Word ({{topic:wordask}}):

```text
Cite literalmente a seção 5 deste documento, exatamente como está escrita, incluindo o limite de
porosidade.
```

*Confira:* a citação na seção 5, na página.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Algo "ainda em discussão" foi resolvido há muito tempo | A resposta só leu os últimos 30 dias | Informe o período no prompt |
| A resposta menciona um arquivo, mas não o que ele diz | O Copilot não consegue ler arquivos, imagens nem componentes do Loop na conversa | Abra o arquivo |
| Não há a opção **Resumir conversa** (*Summarize thread*) | A conversa tem menos de 1.000 caracteres | Leia-a; ela é curta |
| Um ponto que você não encontra em nenhuma mensagem | Ele não tem fonte | Não aja com base nele até encontrar a mensagem |
<!-- /unknown -->

## Termos-chave

**Chat**: uma troca de mensagens entre pessoas específicas no Teams, individual ou em grupo.

**Canal** (*channel*): um espaço compartilhado dentro de uma equipe, onde as publicações e as respostas a
elas ficam visíveis para os membros da equipe.

**Conversa** (*thread*): uma publicação de canal e todas as respostas a ela.

<!-- unknown since=2026-12 -->
**Fontes** (*Sources*): os links abaixo de uma resposta do Copilot que abrem as mensagens em que ela se
baseou.
<!-- /unknown -->
