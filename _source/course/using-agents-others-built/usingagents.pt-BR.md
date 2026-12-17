---
title: Usando agentes que alguém publicou
source: 8b6a47d0
---
## TL;DR

Um **agente** é um assistente que um colega criou para um trabalho específico, com as próprias instruções e
os próprios documentos. Ele aparece no Teams ou no Microsoft Copilot e responde do mesmo jeito que o
Copilot: com fluência, com citações e, às vezes, errado. Avalie-o do mesmo jeito. **Leia o que ele cita,
perceba quando a sua pergunta está fora do trabalho dele e avise quem o publicou quando uma resposta estiver
errada.** Você é a única pessoa que vê a resposta, então é a única que pode fazer isso.

## Por que isso importa

Um agente parece mais oficial do que o Copilot: tem nome, ícone, e foi um colega que o criou. Isso facilita
confiar demais nele.

Mas ele roda no mesmo tipo de modelo que você conheceu em {{module:how-copilot-works}}. Restringi-lo a um
trabalho o torna melhor nesse trabalho, não infalível. E quem o publicou não vê a sua conversa, então uma
resposta errada que você não relata continua errada para todo mundo.

## Como funciona

### Onde encontrar um agente

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
A Microsoft documenta estes caminhos para os agentes criados no Copilot Studio:

- **No Teams**, pela loja de aplicativos: **Criado para sua organização** (*Built for your org*) lista os
  agentes que um administrador aprovou para todos, e **Criado com o Power Platform** (*Built with Power
  Platform*) lista os agentes compartilhados com você. Selecione **Adicionar** (*Add*), e o agente aparece
  na lista à esquerda.
- **No Microsoft Copilot**, digite **@** e escolha o agente.
- **Na Microsoft 365 Agent Store**, em **Criado pela sua organização** (*Built by your org*).
- **Por um link de instalação** que um colega manda para você. Esses links não funcionam no aplicativo
  móvel do Teams.

Um administrador também pode fixar um agente na barra de aplicativos do Teams para você. O caminho foi
conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### Do que ele é feito

Quem o publicou escolheu as **instruções** dele (para que ele serve e como responder), o **conhecimento**
dele (os documentos e sites a partir dos quais ele responde) e, às vezes, **ações** que consultam
informações em outros sistemas. Você não consegue ver as instruções. Você pode ler a descrição, e o que
cada resposta cita.

Quando um agente pesquisa no SharePoint, ele faz isso como você, então {{topic:visibility}} continua
valendo: ele não consegue mostrar a você um documento que você mesmo não poderia abrir.

<!-- verified tenant=2026-10 -->
Se um agente publicado abre para você depende de como ele foi criado e das configurações da sua
organização. Se um agente que mandaram para você não abrir, pergunte a quem o publicou, não ao suporte
técnico.
<!-- /verified -->

## Na prática na In Company

O **In Company Production Assistant** é um agente no Teams. Ele responde a partir da biblioteca Controlled
Documents e do site Standards, e consulta ordens de serviço e notificações de qualidade. A descrição dele
diz o que ele não faz: decidir o que acontece com uma peça não conforme, nem alterar nenhum registro.

Você pergunta a ele, num chat individual:

> *Qual é o status da ordem de serviço 100004521, e qual documento cobre a inspeção que ela está
> aguardando?*

Ele responde que a ordem de serviço está liberada e em processo na operação `0020`, Cladding, travada pela
notificação de qualidade `300001234`, em aberto, por porosidade no revestimento. Para a inspeção, ele cita a
instrução de trabalho `SWI70000318`, seção 5.

### Auditando a resposta

As duas metades vêm de lugares diferentes.

**A metade do documento** tem citação, então confira-a como faria no Chat ({{topic:m365chat}}). Abra o
PDF. É a revisão liberada? A seção 5 diz o que a resposta afirma: revestimento de no mínimo 3,0 mm em todos
os pontos de medição? Se ele tiver citado a página *Weld Overlay Acceptance Criteria*, lembre-se de que essa
página remete à instrução de trabalho.

**A metade do status** foi consultada, não citada. Confira aquilo com base no que você vai agir: abra a QN
`300001234`, se você tiver acesso, ou confirme com o planejador antes de replanejar em função dela.

### Perguntando fora do trabalho dele

> *Podemos aceitar a porosidade e liberar a unidade?*

Um agente bem construído diz que essa é uma decisão do engenheiro de qualidade designado. Se ele responder
mesmo assim, sem citação, relate o caso.

## Como usar bem

- **Leia a descrição primeiro.** Ela diz para que perguntas o agente foi criado.
- **Espere uma citação para cada afirmação sobre um documento.** Nenhuma citação onde você esperaria uma
  significa um palpite.
- **Relate uma resposta errada a quem publicou o agente**, com a pergunta, a resposta e o que o documento
  citado de fato diz. Se o *documento* estiver errado, avise o responsável por ele.

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
A guia **Sobre** (*About*) do agente no Teams mostra o nome de quem o publicou, se a pessoa o preencheu. Os
agentes no Microsoft Copilot não aceitam reações, então um polegar para baixo ali pode não chegar a
ninguém: avise quem o publicou diretamente. Nos canais e nos chats em grupo do Teams, um agente não
consegue usar conhecimento que exige a sua entrada, como o SharePoint, então pergunte num chat individual.
E uma atualização de quem publicou não chega a uma conversa já em andamento. Digite **Recomeçar** (*Start
over*) para recebê-la. O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Resposta fluente, sem citações, sobre um assunto que ele deveria conhecer | Fora dos documentos dele, respondida a partir de conhecimento geral | Trate-a como palpite; pergunte ao responsável pelo documento |
| Boas respostas num chat individual, respostas fracas num canal | Sem conhecimento do SharePoint nos canais | Pergunte a ele num chat individual |
| Quem publicou diz que corrigiu, e você recebe a resposta antiga | A sua conversa é anterior à atualização | Digite **Recomeçar** (*Start over*) |
<!-- /unknown -->

## Termos-chave

**Agente** (*agent*): um assistente criado para um trabalho específico, com as próprias instruções, o
próprio conhecimento e, às vezes, ações.

**Publicador** (*publisher*): a pessoa ou equipe que criou o agente e o disponibilizou.
