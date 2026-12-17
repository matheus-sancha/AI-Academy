---
title: Copilot no Outlook
intro: O e-mail é onde a maioria das pessoas conhece o Copilot, e onde um rascunho ruim causa mais estrago.
source: bb95f06b
---
## Para que serve este módulo

O e-mail é onde a maioria das pessoas conhece o Copilot. O botão fica no topo de toda conversa longa e na
barra de ferramentas de toda mensagem que você escreve. É também onde um rascunho ruim causa mais estrago.
Um slide ou um parágrafo é relido antes de alguém agir com base nele. Um e-mail é enviado, e um e-mail
enviado é um compromisso com o seu nome.

O Copilot no Outlook faz quatro coisas úteis: resume uma conversa, redige uma mensagem, orienta um
rascunho que você escreveu e marca qual e-mail recebido parece importante. A Microsoft dá o mesmo alerta
para todas elas: o que ele gera *"pode conter imprecisões ou material confidencial. Não deixe de revisar e
verificar as informações que ele gera."*

Os cinco módulos de aplicativos têm a mesma estrutura (perguntar, criar, uma especialidade, limites). A
especialidade do Outlook é a caixa de entrada: colocar tudo em dia depois de um tempo fora, quando o
Copilot pode sugerir o que precisa de você, mas não tem como saber.

## Antes de começar

{{module:prompting}} vale para todos os pedidos deste módulo, especialmente {{topic:clarity}} (diga o que
você precisa de uma conversa) e {{topic:iterate}} (ajuste um rascunho em vez de aceitá-lo).
{{topic:visibility}} explica por que o Copilot vê a sua própria caixa de correio e nada além dela.
{{topic:wordmake}} ensina o hábito em que este módulo mais se apoia: quanto mais do conteúdo for seu antes
de o Copilot começar, menos ele inventa.

Reserve cerca de 40 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- ler o resumo de uma conversa em busca do que foi decidido, do que ainda está em aberto e de quem deve o
  quê, e conferir cada ponto na mensagem que ele cita;

<!-- unknown since=2026-12 -->
- escrever você mesmo os fatos de uma resposta, depois usar a orientação para mudar como ela é recebida,
  e conferir o que *Aplicar todas as sugestões* (*Apply all suggestions*) reescreveu;
<!-- /unknown -->

- configurar a priorização da caixa de entrada antes de precisar dela, ensinar a ela o que importa para
  você e tratar as marcações dela como ponto de partida;
- dizer o que o Copilot no Outlook não alcança (caixas de correio compartilhadas, de arquivo morto e de
  grupo, e-mails criptografados) e o que um resumo ou um rascunho pode perder;
- ler todo rascunho por inteiro antes de enviá-lo.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído.
Veja o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

Um trabalho conduz o módulo. Três documentos controlados estão com a data de revisão vencida: o
`SOP70000114` *Engineering Change Notification Process*, a `SWI70000318` *Cladding Preparation and
Inspection* e a `TDS70000044`, uma folha de dados técnicos. O controlador de documentos da In Company
precisa fazer com que cada um seja revisado. Uma conversa com responder a todos sobre eles já chegou a
vinte e três mensagens. O controlador a resume, escreve aos responsáveis, coloca tudo em dia depois de uma
semana fora e descobre até onde o Copilot alcança. Só os documentos e os e-mails sobre eles são usados.
Nenhum dado de sistema está envolvido.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. O resumo do Copilot de uma conversa longa diz que "os três documentos serão revisados novamente até o fim do mês". Como você confere isso antes de agir?</summary>

Abra a citação numerada por trás dessa linha e leia você mesmo as últimas mensagens. As conversas mudam
de rumo no fim, e um resumo pondera a conversa inteira. Aqui, duas mensagens antes do fim, o responsável
pela folha de dados propôs retirar a `TDS70000044` em vez de revisá-la. Leia o resumo em busca de
decisões, perguntas em aberto e responsáveis, não da história. Releia {{topic:mailask}}.
</details>

<details>
<summary>2. Você pede ao Copilot que redija "um lembrete para os responsáveis pelos três documentos vencidos". O rascunho é educado, claro e oferece uma prorrogação de 30 dias. O que deu errado?</summary>

Nada lhe informou os fatos, então ele forneceu fatos prováveis, e uma prorrogação é um compromisso que
você não pode assumir. Escreva você mesmo os fatos: qual documento, qual data, o que você precisa de cada
responsável.

<!-- unknown since=2026-12 -->
Depois use **Orientação do Copilot** (*Coaching by Copilot*) para melhorar o tom e a clareza. Se
escolher *Aplicar todas as sugestões* (*Apply all suggestions*), leia o que ele reescreveu, porque ele
gera o texto de novo.
<!-- /unknown -->

Releia {{topic:mailmake}}.
</details>

<!-- unknown since=2026-12 -->
<details>
<summary>3. Você voltou de uma semana fora. Ligou a priorização (Prioritize) na manhã em que voltou, e nenhum e-mail da semana passada está marcado. Está com defeito?</summary>

Não. O Copilot só prioriza os e-mails que chegam depois que o recurso é ligado. Ele não volta às mensagens
mais antigas. Ligue-o antes de precisar dele, e ensine-o nas configurações dele com frases como *"É sobre
um documento controlado com a data de revisão vencida"*. Releia {{topic:mailtriage}}.
</details>
<!-- /unknown -->

<details>
<summary>4. A equipe de controle de documentos da In Company compartilha uma caixa de correio. O botão de resumo do Copilot não aparece nela. Por quê, e o que você faz?</summary>

A Microsoft diz que o Copilot no Outlook funciona só na sua caixa de correio principal, não em caixas
compartilhadas, delegadas, de grupo ou de arquivo morto. Ele também não consegue ler e-mails
criptografados com S/MIME ou com a Criptografia de Chave Dupla (*Double Key Encryption*). Leia essas
conversas você mesmo. Releia {{topic:maillimits}}.
</details>

<details>
<summary>5. O resumo da conversa está correto, e a sua resposta está pronta para enviar. Uma mensagem do início dizia que a folha de dados é citada numa especificação de fornecedor. Nem o resumo nem a sua resposta mencionam isso. O problema é de quem?</summary>

Seu. Um resumo mantém o que a conversa repete e descarta o que foi dito uma vez. Uma ressalva que ninguém
respondeu é exatamente o que some. Antes de uma resposta que comprometa alguém com qualquer coisa, passe os
olhos pela conversa em busca de condições e alertas, e leia o rascunho inteiro antes de enviá-lo. Releia
{{topic:maillimits}}.
</details>
