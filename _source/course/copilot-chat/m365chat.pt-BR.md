---
title: Microsoft Copilot Chat
source: eb9ad135
---
## TL;DR

O **Microsoft Copilot Chat** é o assistente que não fica dentro de nenhum documento específico, e todo mundo
com uma conta de trabalho tem acesso a ele. Ele responde a partir do seu **conteúdo de trabalho**, da **web**
e do que você der a ele. Use-o para perguntas que envolvem mais de um arquivo, e confira de qual dessas
fontes veio a resposta.

## Por que isso importa

O Copilot no Word conhece o documento que você tem aberto. O Chat é aonde você vai quando não sabe qual
documento tem a resposta, ou quando ela está espalhada por vários.

É também onde a fonte mais importa. A mesma pergunta pode voltar fundamentada nos procedimentos da In
Company, ou como um resumo fluente do que diz a internet. Só uma das duas fala da sua empresa, e as
citações mostram qual você recebeu.

## Como funciona

### Onde encontrá-lo

<!-- verified tenant=2026-10 -->
A Microsoft lista estas formas de acesso: a web, em `copilot.cloud.microsoft`, o aplicativo Microsoft
Copilot no computador e no celular, o ícone do Copilot no navegador Edge e o Copilot Chat no Teams e no
Outlook. Entre com a sua conta de **trabalho**, não com uma pessoal ({{topic:sensitive}}).
<!-- /verified -->

### A partir do que ele responde

<!-- verified tenant=2026-10 -->
Conectado com a sua conta de trabalho, o Chat responde a partir de:

- uma pesquisa nos seus documentos, e-mails, chats e reuniões, dentro das suas permissões
  ({{topic:tenantgrounding}});
- a web;
- arquivos que você cola, carrega ou seleciona, e o e-mail ou o chat que você tem aberto no Outlook ou no
  Teams.

Pesquisar o seu conteúdo de trabalho é o que faz dele um assistente de trabalho. Se essa pesquisa estiver
desligada, o Chat responde só a partir da web e dos seus arquivos.
<!-- /verified -->

Tudo isso vem com a mesma proteção de dados empresariais, desde que você esteja conectado com a sua conta de
trabalho.

### O seu está pesquisando o seu trabalho?

Um teste rápido, no navegador ou no aplicativo Copilot: pergunte *"Quais documentos nos nossos sites do
SharePoint mencionam o PRJ-2031?"*. Ele deve listar e citar arquivos. Se disser que não consegue, ou
responder em termos gerais, confira se a fundamentação no trabalho está ligada e se você está conectado com
a sua conta de trabalho. (No Outlook não: ali o Copilot vê a sua própria caixa de correio de qualquer
forma.)

### Escolhendo um modelo

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
O Chat oferece três modos: **Automático** (*Auto*), que escolhe por você, **Resposta rápida** (*Quick
Response*) e **Pensar mais a fundo** (*Think deeper*). O caminho foi conferido na interface em inglês; os
nomes em português, ainda não.
<!-- /unknown -->
Nada neste curso depende de qual deles respondeu: os hábitos são os mesmos.
<!-- /verified -->

## Na prática na In Company

### Qual documento cobre a inspeção da preparação de solda?

Você pergunta:

> *Qual documento cobre a preparação de solda e a inspeção do revestimento nos corpos de válvula XT? Informe o
> número do documento e a seção, e indique a fonte.*

A resposta aponta a instrução de trabalho `SWI70000318`, *Cladding Preparation and Inspection*: a seção 4
para a preparação, a seção 5 para a inspeção. Ela cita o PDF na biblioteca Controlled Documents, e também
menciona a página *Weld Overlay Acceptance Criteria* no site Standards.

Agora **confira as citações**. Abra a `SWI70000318`: ela é a revisão liberada, e as seções 4 e 5 dizem o
que a resposta afirma? Abra a página do site Standards: ela diz que a instrução de trabalho prevalece onde
as duas divergem, então ela é um resumo. Use a instrução de trabalho.

Se a resposta não citar nenhum documento da In Company, ela veio da web, por mais que soe como um
procedimento. Anexe a `SWI70000318` e pergunte sobre o arquivo.

### Juntando as informações de um trabalho

> *O que aconteceu no PRJ-2031 esta semana? Use os meus e-mails e chats do Teams, e liste as perguntas em
> aberto com quem as levantou.*

Trate a resposta como um mapa: abra as mensagens que ela cita antes de agir.

## Como usar bem

- **Confira de onde veio uma resposta** antes de confiar nela sobre o seu próprio trabalho.
- **Peça o número do documento e a seção**, e abra a citação.
- **Anexe o arquivo quando souber qual é.** Pesquisar é para quando você não sabe.
- **Comece um novo chat para um novo assunto.** As mensagens antigas continuam no contexto
  ({{topic:context}}).

## Prompts para experimentar

Tudo o que está em {{module:prompting}} vale para estes prompts.

### Diga qual fonte você quer (antes e depois)

**Ponto de partida:** um novo chat, conectado com a sua conta de trabalho.

**Prompt fraco:**

```text
De que EPI eu preciso para o revestimento?
```

**O que voltou:** uma lista genérica da web, sem citar nada da In Company.

**Prompt melhorado:**

```text
O que as regras de segurança e EPI da planta da In Company no SharePoint exigem na célula de revestimento? Cite a regra literalmente e indique a página. Se a página não cobrir a célula de revestimento, diga isso.
```

**Confira:** a citação abre a página de segurança da planta, e a regra citada está nela.

### Duas fontes lado a lado

**Ponto de partida:** um novo chat, com a fundamentação no trabalho ligada.

```text
Compare o que a seção 5.2 da SWI70000318 e a página Weld Overlay Acceptance Criteria no site Standards dizem sobre indicações em superfícies de vedação. Mostre as duas lado a lado, indique as duas fontes e diga qual prevalece onde elas divergem.
```

**Confira:** abra as duas citações e siga a que prevalece.

### Só o arquivo que você deu

**Ponto de partida:** um novo chat com o PDF da `SWI70000318` carregado.

```text
Usando só o arquivo anexado, liste todos os limites da seção 5 com a unidade e a frase de onde cada um vem, citada literalmente. Não acrescente nenhum limite que o arquivo não contenha.
```

**Confira:** encontre cada frase citada no PDF. Um limite sem uma frase por trás foi inventado.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma resposta caprichada que nunca menciona os documentos da In Company | Ele respondeu a partir da web | Anexe o documento, ou pergunte de novo mencionando-o pelo nome |
| "Não consigo acessar os seus arquivos" | Fundamentação no trabalho desligada, ou uma conta pessoal | Veja *O seu está pesquisando o seu trabalho?* |
| A resposta cita uma página de resumo, não o procedimento | Os dois foram encontrados; o resumo ficou bem classificado | Pergunte de novo mencionando o documento que prevalece |

## Termos-chave

**Microsoft Copilot Chat**: o assistente de chat de trabalho da Microsoft, para todo mundo com uma conta de
trabalho.

<!-- unknown since=2026-12 -->
**Automático** (*Auto*): o Chat escolhendo o modelo por você.
<!-- /unknown -->

**Fundamentação na web** (*web grounding*): responder a partir de uma pesquisa na web, não do conteúdo da
sua organização.
