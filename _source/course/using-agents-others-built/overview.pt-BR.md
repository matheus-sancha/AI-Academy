---
title: Usando agentes que outras pessoas criaram
intro: Os agentes que seus colegas publicam aparecem nas ferramentas que você já usa, e são avaliados do mesmo jeito que qualquer outra resposta.
source: ede77965
---
## Para que serve este módulo

Mais cedo ou mais tarde, um colega vai mandar um link para você, ou você vai encontrar um nome na loja de
aplicativos do Teams: um agente que alguém da sua empresa criou para um trabalho específico. Ele responde a
perguntas sobre ordens de serviço, ou sobre uma política, ou sobre uma linha de produtos, a partir de um
conjunto de documentos que quem o publicou escolheu.

Este módulo trata de encontrar um agente do lado de quem o usa. É uma lição só, porque nada num agente exige
uma técnica nova. Exige os hábitos que você já tem, aplicados a um assistente que parece mais oficial do que
o Copilot e erra pelos mesmos motivos.

## Antes de começar

{{module:how-copilot-sees-your-work}}, especialmente {{topic:visibility}}: um agente que pesquisa no
SharePoint faz isso com as suas permissões. {{topic:m365chat}} mostra como conferir uma citação, e este
módulo faz a mesma coisa com as citações de um agente.

Reserve cerca de 15 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- encontrar um agente que a sua organização publicou, no Teams ou no Microsoft Copilot;
- ler a descrição de um agente e dizer para que perguntas ele foi e não foi criado;
- auditar uma resposta que mistura um documento citado com algo que o agente consultou;
- reconhecer uma pergunta fora do trabalho de um agente, e o que um bom agente faz com ela;
- relatar uma resposta errada à pessoa certa, com detalhes suficientes para corrigi-la.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído.
Veja o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

O agente é o **In Company Production Assistant**, no Teams. Você pergunta a ele sobre a ordem de serviço
`100004521`, travada por uma notificação de qualidade, e sobre a inspeção que se aplica. A resposta cita a
instrução de trabalho `SWI70000318` para uma metade e não tem nada a citar para a outra. Depois você
pergunta algo que ele foi orientado a não decidir.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. Um agente foi criado pela equipe de qualidade da sua empresa e aprovado por um administrador. Você pode usar as respostas dele sem conferi-las?</summary>

Não. A aprovação significa que um administrador concordou que ele pode ser oferecido à organização. Ela não
confere as respostas, e ninguém conseguiria: elas são geradas do zero para cada pergunta. O agente roda no
mesmo tipo de modelo que o Copilot e erra pelos mesmos motivos, então leia o que ele cita. Releia
{{topic:usingagents}}, e {{topic:hallucination}} para entender por quê.
</details>

<details>
<summary>2. O Production Assistant diz que a ordem de serviço 100004521 está travada pela QN 300001234 e cita a SWI70000318 para a inspeção. Que parte você pode conferir abrindo a citação?</summary>

Só a inspeção. A citação é a instrução de trabalho, então abra-a, confira se é a revisão liberada e confira
se a seção 5 diz o que a resposta afirma. O status e a QN foram consultados, não citados, então não há
documento para abrir. Confira-os no registro, se você tiver acesso, ou com o planejador, antes de agir com
base neles. Releia {{topic:usingagents}}.
</details>

<details>
<summary>3. Você pergunta ao assistente se a porosidade pode ser aceita e a unidade liberada. Ele responde com um sim confiante. O que está errado, e o que você faz?</summary>

A pergunta estava fora do trabalho dele. Decidir o que acontece com uma peça não conforme cabe ao
engenheiro de qualidade designado, e a descrição do agente diz que ele não vai tomar essa decisão. Um sim
confiante, sem nada citado, é o agente respondendo a partir de conhecimento geral. Não aja com base nisso,
e relate o caso a quem o publicou, com a pergunta e a resposta, porque a próxima pessoa pode não perceber.
Releia {{topic:usingagents}}.
</details>

<details>
<summary>4. O assistente cita literalmente a SWI70000318 com precisão, mas você sabe que o próprio procedimento está desatualizado. A quem você avisa: a quem publicou o agente ou ao responsável pelo documento?</summary>

Ao responsável pelo documento. O agente fez o trabalho dele: encontrou o documento certo e o citou
corretamente. A correção cabe ao documento, e, depois que ele for liberado, o agente vai responder a partir
da nova revisão. Avise quem publicou o agente quando a resposta não bater com o que o documento diz. Releia
{{topic:usingagents}}.
</details>

<details>
<summary>5. O assistente dá boas respostas num chat individual. A sua equipe o adiciona a um canal, e lá ele não encontra nenhum procedimento. Está com defeito?</summary>

Não. Nos canais e nos chats em grupo do Teams, um agente criado no Copilot Studio não consegue usar
conhecimento que exige a sua própria entrada, como o SharePoint, então os documentos a partir dos quais ele
responde não ficam disponíveis ali. Pergunte a ele num chat individual. (Um colega que pergunta ao mesmo
agente e recebe uma citação que você não recebe é outra coisa: permissões, não um defeito.) Releia
{{topic:usingagents}}, e {{topic:visibility}}.
</details>
