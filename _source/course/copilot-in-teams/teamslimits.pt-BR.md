---
title: Onde o Copilot no Teams deixa a desejar
source: aecd1b1e
---
## TL;DR

No Teams, o que o Copilot consegue fazer depende de uma configuração que outra pessoa escolheu. Ele funciona
durante uma reunião sem transcrição, mas perguntar sobre ela **depois** exige uma transcrição, e essa é uma
escolha do organizador. Então duas reuniões no mesmo dia podem render uma recapitulação completa e nada. Uma
transcrição também pode entender errado, e tudo o que é construído sobre ela herda o erro.

## Por que isso importa

As pessoas acham que o Copilot se lembra de todas as reuniões. Ele só se lembra das transcritas, e a manhã
seguinte é um mau momento para descobrir isso.

## Como funciona

### A configuração do organizador

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
O organizador define **Permitir Copilot e Facilitador** (*Allow Copilot and Facilitator*) em **Opções de
reunião online** (*Online meeting options*) > **Copilot e outras IAs** (*Copilot and other AI*). Há três
escolhas:

| Configuração | Durante a reunião | Depois dela |
|---|---|---|
| **Durante e após a reunião** (*During and after the meeting*) | O Copilot começa quando a transcrição começa | Pergunte sobre ela e veja a recapitulação |
| **Somente durante a reunião** (*Only during the meeting*) | O Copilot funciona sem transcrição | *"Os dados de fala convertidos em texto que não foram transcritos e as interações com o Copilot deixarão de estar disponíveis"* |
| **Desativado** (*Off*) | Nada de Copilot. A gravação e a transcrição também ficam desligadas | Nada |

O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

As perguntas frequentes da Microsoft: *"Depois da reunião, o Copilot vai responder às perguntas usando a
transcrição disponível mais recente. Se não houver transcrição disponível, o Copilot só estará disponível
para o chat da reunião."* Se alguém começar a transcrever no meio da reunião, o Copilot cobre só a parte
transcrita.

### Quem pode iniciar uma transcrição

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Na reunião, **Mais ações** (*More actions*) > **Gravar e transcrever** (*Record and transcribe*) >
**Iniciar transcrição** (*Start transcription*), depois confirme o idioma falado. Iniciar a gravação inicia
a transcrição automaticamente. Quem pode fazer isso é uma opção da reunião que o organizador define:
organizadores e coorganizadores, também os apresentadores, ou ninguém. O caminho foi conferido na interface
em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

Então, se uma reunião importa, fale com o organizador antes, ou decida antes de as pessoas entrarem, se a
reunião for sua.

### Outras reuniões e outros conteúdos

- **Reuniões fora da In Company.** A Microsoft: *"O Copilot não funciona em reuniões hospedadas fora da
  organização do participante."*
- **Conteúdo compartilhado.** Nos chats, o Copilot não consegue ler imagens, componentes do Loop nem
  arquivos compartilhados ({{topic:teamsask}}).
- **Idiomas.** A Microsoft lista inglês, espanhol, japonês, francês, alemão, português, italiano e chinês
  simplificado.

### Quando a transcrição está errada

O Copilot identifica as pessoas pela *"primeira sequência de caracteres do nome de exibição do
participante"*. Dois participantes com o mesmo primeiro nome parecem a mesma pessoa. As pessoas também podem
ocultar a própria identidade nas transcrições.

<!-- verified tenant=2026-10 -->
As páginas da Microsoft não dizem quão bem a transcrição lida com números de documento e de peça, nomes ou
duas pessoas falando ao mesmo tempo.
<!-- /verified -->

Parta do princípio de que ela pode errar: a recapitulação repete o que a transcrição entendeu errado.

## Na prática na In Company

Duas reuniões no mesmo dia, ambas sobre a revisão C da `SWI70000318`.

<!-- unknown since=2026-12 -->
**A revisão de projeto da manhã** está configurada para *Durante e após a reunião* (*During and after the
meeting*) e é transcrita. O engenheiro de qualidade confere as tarefas da recapitulação
({{topic:teamsrecap}}) e pergunta o que foi decidido sobre a seção 5.

**A chamada da tarde com a célula de revestimento** foi marcada por outra pessoa, com o Copilot em *Somente
durante a reunião* (*Only during the meeting*). O engenheiro usou o Copilot para se pôr em dia depois de entrar
atrasado. Na manhã seguinte, perguntar o que a célula combinou sobre a fila de furos XT não dá em nada: sem
transcrição, o Copilot só tem o chat da reunião. O engenheiro publica ali o que lembra e pede à célula que
corrija.
<!-- /unknown -->

De volta à recapitulação da manhã, uma linha diz *"Revisão C da SWI70000381 a ser liberada depois da
qualificação."* A transcrição entendeu *318* como *381*, e a recapitulação repetiu. Não existe
`SWI70000381`. O engenheiro corrige o número antes de as anotações irem para qualquer lugar.

## Como usar bem

- **Decida sobre a transcrição antes da reunião**, ou peça ao organizador que decida.
- **Faça as suas próprias anotações** quando uma reunião não for transcrita.
- **Confira números de documento e nomes** numa recapitulação.
- **Fique atento a primeiros nomes repetidos** nas tarefas e nas respostas.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Um número entendido errado.** *Ponto de partida:* a guia **Recapitulação** (*Recap*) de uma reunião
transcrita.
<!-- /unknown -->

```text
Liste todos os números de documento, de ECN e de peça mencionados nesta reunião, com o horário em que cada
um foi dito.
```

*Confira:* cada número na biblioteca Controlled Documents. Um número que não está lá, como `SWI70000381`,
foi entendido errado.

<!-- unknown since=2026-12 -->
**Sem transcrição depois.** *Ponto de partida:* o Copilot durante uma reunião configurada para *Somente
durante a reunião* (*Only during the meeting*).
<!-- /unknown -->

```text
Resuma o que foi combinado até agora sobre a fila de furos XT, e quem está fazendo o quê.
```

*Confira:* cole o resumo no chat da reunião antes de ela terminar, e peça à célula que o corrija.

**Antes e depois: meia transcrição.** *Ponto de partida:* o chat de uma reunião transcrita a partir do meio.

```text
O que foi decidido nesta reunião?
```

*Resultado:* as decisões da segunda metade, como se fossem as da reunião inteira. *Melhorado:*

```text
Quando a transcrição começa? Liste o que foi decidido depois disso, com os horários.
```

*Confira:* complete você mesmo a primeira metade.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| O Copilot não sabe nada da reunião de ontem | Ela estava configurada para *Somente durante a reunião* (*Only during the meeting*), ou não foi transcrita | Faça anotações; transcreva da próxima vez |
| O Copilot cobre só a segunda metade | A transcrição começou no meio da reunião | Complete você mesmo a primeira metade |
| Nada de Copilot na reunião de um fornecedor | Ela é hospedada fora da sua organização | Faça as suas próprias anotações |
| Um número de documento errado na recapitulação | A transcrição o entendeu errado | Confira os identificadores na fonte |
| Uma tarefa com a pessoa errada | Dois participantes têm o mesmo primeiro nome | Confira quem falou, na transcrição |
<!-- /unknown -->

## Termos-chave

**Organizador** (*organiser*): a pessoa que marcou a reunião e controla as opções dela.

**Opções da reunião** (*meeting options*): as configurações de uma reunião, incluindo o Copilot e a
transcrição.

**Transcrição ao vivo** (*live transcription*): o Teams convertendo a fala em texto, com nomes e registros de
horário, enquanto a reunião acontece.
