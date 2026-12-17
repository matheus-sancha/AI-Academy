---
title: Fundamentado no seu próprio trabalho
source: 31ffd791
---
## TL;DR

O Copilot não responde só a partir do que o modelo aprendeu no treinamento. Antes de o modelo ver a sua
pergunta, o Copilot **pesquisa o conteúdo da sua organização** (documentos, e-mails, chats e reuniões) e
passa o que encontrou junto com a sua mensagem. Isso o torna útil no trabalho e muda a forma como ele erra:
o erro típico deixa de ser um fato inventado e passa a ser **uma frase real do documento errado**.

<!-- verified tenant=2026-10 -->
Conectado com a sua conta de trabalho, o Copilot faz essa busca onde quer que você o use: no Chat e no
Word, no Excel, no PowerPoint, no Outlook e no Teams. Se respostas que deveriam conhecer os seus documentos
nunca citam nenhum, confira a configuração no fim de *Como funciona*.
<!-- /verified -->

## Por que isso importa

Um modelo que nunca viu os documentos da In Company só consegue produzir texto plausível sobre eles
({{topic:hallucination}}). A fundamentação coloca os documentos reais à frente dele, e o Copilot faz essa
busca por você, todas as vezes.

Isso muda o risco de lugar, em vez de eliminá-lo. Uma resposta montada a partir dos seus próprios arquivos
soa confiável porque *está* citando algo real. A pergunta deixa de ser "ele inventou isso?" e passa a ser
"de qual documento isso veio, e é o documento certo?"

## Como funciona

```mermaid
flowchart LR
  P["Seu prompt"] --> G["<b>Fundamentação</b><br/>pesquisa o seu conteúdo de trabalho<br/>(só o que você consegue abrir)"]
  G --> L["O modelo<br/>prompt + o que foi encontrado"]
  L --> R["Resposta<br/>com citações"]
```

O Copilot **fundamenta** o seu prompt: ele procura material relevante no conteúdo da sua organização no
Microsoft 365 e o acrescenta ao prompt. O modelo escreve a partir dos dois, e a resposta volta com citações
do que ele usou.

Essa busca não é uma simples correspondência de palavras-chave. A Microsoft monta um **índice semântico**
(*semantic index*) do conteúdo da sua organização, que encontra correspondências pelo significado e também
pela redação, então "verificações do revestimento" pode encontrar um documento que só diz "overlay
inspection". Esse alcance também é o motivo de ele às vezes encontrar um documento *sobre* o
assunto certo que não é o documento certo.

Dois limites dão forma ao resto deste módulo: ele só pesquisa o que você já poderia abrir
({{topic:visibility}}) e só encontra o que foi indexado ({{topic:missingcontent}}).

A Microsoft afirma que os prompts, as respostas e o conteúdo que o Copilot lê para respondê-los não são
usados para treinar os modelos de base.

<!-- verified tenant=2026-10 -->
No Copilot Chat, a fundamentação no seu conteúdo de trabalho pode ser desligada. A documentação da
Microsoft chama isso de **Work IQ**. Se uma resposta que deveria conhecer os seus documentos parece uma
resposta da web, confira essa configuração primeiro.
<!-- /verified -->

## Na prática na In Company

Você pergunta ao Copilot Chat:

> *Qual é a espessura mínima do revestimento no furo de um corpo de válvula XT depois da operação de
> revestimento?*

O Copilot encontra dois documentos que você consegue abrir: a instrução de trabalho `SWI70000318`, um PDF na
biblioteca Controlled Documents, e a tabela-resumo *Weld Overlay Acceptance Criteria* no site Standards da
In Company. Os dois mencionam a espessura do revestimento.

Suponha que a resposta cite literalmente a tabela-resumo e indique a fonte corretamente. Cada palavra é real.
Mas a página do Standards diz que **a instrução de trabalho prevalece onde as duas divergirem**, então a
resposta só está certa se o resumo estiver atualizado, e ela não tem como dizer se está.

A correção não é uma pergunta melhor. É ler a citação:

| Você vê | Você faz |
|---|---|
| Uma citação da tabela-resumo | Abra-a, e repare que ela remete à `SWI70000318` |
| Uma citação da `SWI70000318` | Confira se é a revisão liberada, depois confira se a seção 5 diz o que a resposta diz |
| Nenhuma citação | Trate a resposta como não fundamentada |

Perguntando com base na própria instrução de trabalho, a resposta que você quer diz: *revestimento acabado
com no mínimo 3,0 mm em todos os pontos de medição (`SWI70000318`, seção 5).*

> [!IMPORTANT]
> Uma resposta fundamentada é tão boa quanto o documento que ela encontrou. O Copilot não distingue um
> procedimento do resumo que alguém fez dele.

## Como usar bem

- **Leia as citações como parte da resposta**: qual documento, qual revisão, qual seção.
- **Diga qual é a fonte quando você souber.** *"De acordo com a `SWI70000318`…"* restringe a busca ao
  documento que rege o assunto.
- **Espere e-mails, chats e anotações de reunião nos resultados.** É neles que moram as afirmações
  desatualizadas.
- **Quando ele encontrar a coisa errada, diga isso na próxima mensagem.** *"Use a instrução de trabalho, não
  a página de resumo"* costuma resolver.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma resposta confiante, com uma citação real, que mesmo assim está errada | Ele encontrou um resumo, uma cópia antiga ou um chat, e não o documento que rege o assunto | Abra a citação; diga qual é o documento certo e pergunte de novo |
| Dois colegas recebem respostas diferentes para a mesma pergunta | Cada busca só alcança o que aquela pessoa consegue abrir | Esperado: compare as citações, não as respostas |
| A resposta parece ter vindo da internet | Fundamentação no trabalho desligada, ou uma conta pessoal | Ligue a fundamentação no trabalho, entre com a sua conta de trabalho, ou anexe o documento |

## Termos-chave

**Fundamentação** (*grounding*): encontrar material relevante e acrescentá-lo ao seu prompt antes de o
modelo responder.

**Índice semântico** (*semantic index*): o índice da Microsoft para o conteúdo da sua organização, que
encontra correspondências pelo significado e também pela redação.

**Conteúdo de trabalho** (*work content*): os documentos, e-mails, chats e reuniões do Microsoft 365 que
você consegue abrir.
