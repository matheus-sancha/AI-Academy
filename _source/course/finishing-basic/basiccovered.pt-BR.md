---
title: O que você já consegue fazer
source: a57046f2
---
## TL;DR

Agora você sabe por que o Copilot inventa coisas, como pedir o que você realmente quer, o que ele consegue e
o que não consegue ver dentro da empresa, e como usá-lo no Chat, nos cinco aplicativos do Office e nos
agentes de outras pessoas **sem acreditar na palavra dele para nada**. Isso é tudo o que o primeiro nível
deste curso tem, e, para a maioria das pessoas, é tudo de que elas precisam. O que ele não faz é ensinar
você a construir um agente. Esse é outro trabalho, e uma porta que você pode deixar fechada.

## Por que isso importa

Um curso que simplesmente para deixa você adivinhando quais partes eram o essencial. A maior parte do que
você leu era detalhe em torno de alguns hábitos, e os hábitos são o que faz o Copilot valer a pena. O
detalhe você pode consultar de novo.

Também vale a pena deixar claro o que você ainda não consegue fazer, para que ninguém, nem você, confunda
concluir o nível com algo que ele não é.

## Como funciona

### Sete hábitos

Eles são o nível, resumido. Cada um indica o módulo a reler quando o hábito falhar.

1. **Espere algo fluente e errado.** O Copilot escreve o que é provável, não o que foi conferido, e preenche as
   lacunas com invenções plausíveis. {{module:how-copilot-works}}
2. **Deixe pouco para ele adivinhar.** Diga o objetivo, a fonte, o público e o formato da resposta. Divida
   trabalhos grandes em etapas conferidas. {{module:prompting}}
3. **Saiba o que ele poderia ver.** O Copilot pesquisa o que você pode abrir, e nada mais. Um arquivo que
   não aparece tem uma causa que você consegue nomear. Alguns conteúdos nunca entram ali.
   {{module:how-copilot-sees-your-work}}
4. **Escolha o lugar certo.** O Chat para perguntas que atravessam o seu trabalho, o aplicativo para o
   arquivo que está aberto. {{module:copilot-chat}}
5. **Comece pelo seu próprio conteúdo.** Resumos, tabelas, apresentações e respostas construídos a partir
   de uma fonte que você forneceu podem ser conferidos. Os construídos a partir de uma descrição de uma
   linha, não. {{module:copilot-in-word}}, {{module:copilot-in-excel}}, {{module:copilot-in-powerpoint}}
6. **Leia antes que saia das suas mãos.** Uma resposta redigida pelo Copilot ou uma recapitulação de
   reunião sai com o seu nome. {{module:copilot-in-outlook}}, {{module:copilot-in-teams}}
7. **Avalie todo assistente do mesmo jeito.** Um agente que um colega criou é conferido como o Copilot, e
   você relata o que está errado. {{module:using-agents-others-built}}

Por baixo dos sete: **abra a citação.** É a única etapa que transforma uma resposta fluente numa resposta
que você pode usar.

### O que ficou de fora

Construir agentes, conectar o Copilot a outros sistemas, mudar as configurações da sua organização e
automatizar o trabalho. Isso exige as ferramentas e as responsabilidades de quem constrói. Se você quiser
isso, o curso continua para engenheiros e começa com uma verificação de prontidão sobre tudo o que está
acima: {{module:what-you-already-know}}.

## Na prática na In Company

Esta é uma semana de trabalho na In Company, com o hábito que importa em cada etapa:

- **Segunda-feira.** Você transforma *"resuma esta QN"* num prompt que indica o público e cinco títulos,
  para a notificação de qualidade `300001234`. *Deixe pouco para ele adivinhar.*
- **Terça-feira.** Você pergunta ao Chat qual documento cobre a inspeção da preparação de solda. Ele cita a
  `SWI70000318` e uma página de resumo, e você abre as duas antes de escolher a instrução de trabalho.
  *Abra a citação.*
- **Quarta-feira.** Você transforma dez certificados de material de fornecedores numa única tabela e depois
  confere no PDF correspondente cada linha que o Copilot acrescentou. *Comece pelo seu próprio conteúdo.*
- **Quinta-feira.** Você mesmo escreve o lembrete sobre os documentos com a data de revisão vencida, deixa
  o Copilot orientá-lo e lê o que ele mudou antes de enviar. *Leia antes que saia das suas mãos.*
- **Sexta-feira.** O Production Assistant responde com confiança a uma pergunta sobre uma ordem de serviço,
  fora do trabalho dele. Você avisa quem o publicou. *Avalie todo assistente do mesmo jeito.*

Nada disso é construir alguma coisa, e tudo isso é trabalho feito mais rápido sem ser feito pior.

## Como usar bem

- **Guarde os prompts que funcionaram** onde você vai encontrá-los de novo ({{topic:iterate}}).
- **Volte a uma lição, não ao nível inteiro.** Cada hábito acima indica o módulo dele.
- **Quando o seu acesso mudar, releia {{topic:visibility}} e {{topic:missingcontent}}.** Uma nova equipe ou
  um novo site muda da noite para o dia o que o Copilot consegue alcançar, e os erros dele também.
- **Continue aprendendo com o próprio material da Microsoft.** Ele muda mais rápido do que qualquer curso.

<!-- verified tenant=2026-10 -->
O site de adoção da Microsoft, *Accelerate your Microsoft Copilot adoption*, tem links para uma **Prompt
Gallery** de prompts prontos para usar e para um **AI Skills Navigator** de trilhas de aprendizado. O hub
do Microsoft Copilot no Microsoft Learn tem links para o **Microsoft Copilot training** (treinamento) e
para uma biblioteca de **scenarios** (cenários) para o Copilot. Boa parte do próprio hub foi escrita para a
equipe de TI, não para os usuários.
<!-- /verified -->

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Você parou de usar o Copilot depois de uma resposta ruim | A causa nunca foi conferida: nenhuma fonte, a fonte errada ou um prompt vago | Releia {{topic:hallucination}}, depois tente de novo com o documento anexado |
| Você parou de abrir as citações | O Copilot acertou com frequência suficiente para que conferir parecesse opcional | Continue conferindo tudo o que sai das suas mãos |
| Um colega pede que você construa um agente para ele | Concluir este nível parece uma qualificação | Indique alguém que constrói agentes, ou comece o curso para engenheiros |

## Termos-chave

**Citação** (*citation*): o link para a fonte de onde veio uma resposta. A primeira coisa a abrir.

**Resposta fundamentada** (*grounded answer*): uma resposta escrita a partir de conteúdo que você pode
abrir e conferir, não só a partir do treinamento do modelo.
