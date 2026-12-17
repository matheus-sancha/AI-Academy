---
title: Copilot no Teams
intro: Reuniões e chats. O único módulo de aplicativo em que o que o Copilot consegue fazer depende de uma configuração que outra pessoa controla.
source: 8cab913a
---
## Para que serve este módulo

O Teams é onde se conversa sobre o trabalho: chats, conversas de canal e reuniões. O Copilot ajuda com os
três. Ele coloca você em dia com uma conversa, reformula uma mensagem que você digitou e transforma uma
reunião em anotações e tarefas de acompanhamento. É também o único módulo de aplicativo em que o que o
Copilot consegue fazer depende de uma configuração que outra pessoa controla. Se você pode perguntar sobre
uma reunião depois que ela acaba depende de ela ter sido transcrita.

O próprio alerta da Microsoft cobre tudo isso: as respostas *"nem sempre são precisas, pois são geradas com
base em padrões e probabilidades em dados de linguagem."* No Teams, o custo de um erro costuma ser uma
pessoa. Uma decisão errada é seguida por um canal inteiro, e uma tarefa errada cai em alguém que nunca
concordou com ela.

Os cinco módulos de aplicativos têm a mesma estrutura (perguntar, criar, uma especialidade, limites). A
especialidade do Teams é a recapitulação da reunião.

## Antes de começar

{{module:prompting}} vale para todos os pedidos aqui, especialmente {{topic:clarity}} (peça decisões e
perguntas em aberto, não um relato). {{topic:mailmake}} ensina o hábito em que {{topic:teamsmake}} se
apoia: escreva você mesmo os fatos e depois deixe o Copilot mudar o jeito como eles soam.
{{topic:visibility}} explica por que o Copilot só vê os chats, canais e reuniões de que você participa.

Reserve cerca de 40 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- colocar em dia um chat ou uma conversa de canal pedindo decisões e perguntas em aberto, e conferir cada
  ponto nas fontes dele;
- informar o período quando uma conversa tiver mais de 30 dias, e abrir você mesmo os arquivos
  compartilhados;

<!-- unknown since=2026-12 -->
- usar **Reescrever** (*Rewrite*) e **Ajustar** (*Adjust*) numa mensagem que você escreveu, e notar onde
  uma reescrita mudou o que ela quer dizer;
<!-- /unknown -->

- conferir na transcrição cada tarefa de acompanhamento de uma recapitulação de reunião antes de
  repassá-la;
- explicar por que o Copilot consegue responder sobre uma reunião e não sobre outra, e o que fazer antes de
  uma reunião que importa.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído.
Veja o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

Uma mudança conduz o módulo. A `ECN70000042` está liberada e aguardando a revisão C da `SWI70000318`,
*Cladding Preparation and Inspection*. A revisão C acrescenta uma inspeção por ultrassom antes do
revestimento e deixa mais rigoroso o limite de porosidade. Um engenheiro de qualidade se coloca em dia com
a conversa do canal sobre o assunto, publica uma atualização, revisa a mudança numa reunião e descobre até
onde vai a memória do Copilot sobre essa reunião. Só os documentos e as conversas sobre eles são usados.
Nenhum dado de sistema está envolvido.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. O Copilot diz que uma decisão numa conversa de canal de seis semanas atrás "ainda está em discussão". Você se lembra de ela ter sido acordada. Quem tem razão?</summary>

Provavelmente você. A menos que você diga o contrário, o Copilot só lê os últimos 30 dias de uma conversa,
contados para trás a partir da mensagem mais recente. Um acordo de cinco semanas atrás está fora dessa
janela. Pergunte de novo informando o período, como *"desde que a ECN foi liberada"*, e depois abra a fonte
que ele indicar. Releia {{topic:teamsask}}.
</details>

<details>
<summary>2. O rascunho de uma instrução de trabalho revisada foi publicado numa conversa como arquivo do Word. O resumo do Copilot diz que o rascunho "foi compartilhado para revisão", mas não o que mudou. Por quê?</summary>

O Copilot no Teams não consegue ler arquivos, imagens nem componentes do Loop compartilhados num chat ou
num canal. Ele consegue ver que um arquivo foi publicado, mas não o que há nele. Abra você mesmo o arquivo,
e peça ao Copilot no Word se quiser um resumo dele. Releia {{topic:teamsask}}.
</details>

<details>
<summary>3. Você digitou "deve ser liberada semana que vem se o inspetor for confirmado" e escolheu Ajustar (Adjust) > confiante (confident). A nova versão diz "será liberada semana que vem". É só o tom?</summary>

Não. A condição sumiu, e *deve ser* virou *será*. Um ajuste de tom pode transformar uma esperança numa
promessa, e uma publicação de canal é lida por pessoas que vão se planejar com base nela.

<!-- unknown since=2026-12 -->
Compare toda reescrita com as suas próprias palavras antes de selecionar **Substituir** (*Replace*),
olhando com mais atenção para datas e condições.
<!-- /unknown -->

Releia {{topic:teamsmake}}.
</details>

<details>
<summary>4. A recapitulação lista "Líder de END providenciar a qualificação do inspetor". Como você confere isso antes de repassar as tarefas?</summary>

Encontre o momento na transcrição, usando os nomes de quem fala e os registros de horário. Leia quem disse
que faria, não quem levantou o assunto. Uma recapitulação pode atribuir uma tarefa a quem a mencionou.
Corrija a tarefa, publique a lista onde os responsáveis vão vê-la e peça a cada um que confirme. Releia
{{topic:teamsrecap}}.
</details>

<details>
<summary>5. A reunião de ontem à tarde usou o Copilot do começo ao fim. Hoje o Copilot não consegue dizer nada do que foi falado. O que aconteceu, e o que teria evitado isso?</summary>

<!-- unknown since=2026-12 -->
A reunião estava configurada para *Somente durante a reunião* (*Only during the meeting*), ou simplesmente
não foi transcrita. Depois da reunião, o Copilot responde a partir da transcrição e, sem ela, só tem o chat da
reunião. O organizador controla isso nas opções da reunião. Antes de uma reunião cujas decisões você vai
precisar, garanta que ela seja transcrita, ou faça as suas próprias anotações.
<!-- /unknown -->

Releia {{topic:teamslimits}}.
</details>
