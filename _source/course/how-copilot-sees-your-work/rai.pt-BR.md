---
title: Princípios de IA Responsável
source: 7647d2bf
---
## TL;DR

A Microsoft constrói o Copilot com base em seis **princípios de IA responsável**: imparcialidade,
confiabilidade e segurança, privacidade e segurança, inclusão, transparência e responsabilidade. Eles foram
escritos para as pessoas que constroem sistemas de IA, mas funcionam igualmente bem como uma lista de
verificação para o seu próprio uso. Duas perguntas cobrem quase tudo: **quem é afetado por esta resposta**
e **como alguém saberia se ela estivesse errada?**

## Por que isso importa

A maior parte deste curso trata de fazer o Copilot dar uma resposta melhor. Esta lição trata do que você
*faz* com uma resposta, quando ela já está boa o bastante para ser usada.

O Copilot torna barato produzir textos com cara de prontos. Ter cara de pronto não é o mesmo que ser justo,
correto ou apropriado, e os princípios flagram os casos em que não é, antes que ele leve o seu nome.

## Como funciona

A Microsoft enuncia cada princípio em uma linha. Aqui estão eles, com o que cada um pede a você como
usuário:

| Princípio | Nas palavras da Microsoft | A pergunta para o seu próprio uso |
|---|---|---|
| **Imparcialidade** (*fairness*) | Os sistemas de IA devem tratar todas as pessoas de forma justa. | Esta resposta julga ou descreve uma pessoa ou um grupo? Com base em que evidência? |
| **Confiabilidade e segurança** (*reliability and safety*) | Os sistemas de IA devem funcionar de forma confiável e segura. | O que acontece se isto estiver errado? Conferi as partes que importam? |
| **Privacidade e segurança** (*privacy and security*) | Os sistemas de IA devem ser seguros e respeitar a privacidade. | Este conteúdo deveria estar numa ferramenta de IA, para começo de conversa, e em qual? ({{topic:sensitive}}) |
| **Inclusão** (*inclusiveness*) | Os sistemas de IA devem capacitar e envolver todas as pessoas, independentemente de sua origem. | Todos os que precisam disto conseguem ler e usar? |
| **Transparência** (*transparency*) | Os sistemas de IA devem ser compreensíveis. | O leitor saberia de onde isto veio, e em que se baseia? |
| **Responsabilidade** (*accountability*) | As pessoas devem ser responsáveis pelos sistemas de IA. | Estou disposto a assumir isto como trabalho meu? |

A responsabilidade sustenta todos os outros. O Copilot redige. **Você** decide o que é enviado, assinado,
arquivado ou usado como base para agir. "O Copilot escreveu" explica como um erro aconteceu. Não transfere
a responsabilidade.

Uma tabela reformatada não precisa de nada disso. Os princípios mostram o seu valor quando uma resposta é
sobre **pessoas**, alimenta uma **decisão** ou sai das suas mãos.

## Na prática na In Company

### Um resumo sobre pessoas

Um líder de equipe pede ao Copilot que resuma o chat do Teams do mês passado sobre os atrasos no projeto
`PRJ-2031`, e depois:

> *Quais operadores causaram mais atrasos?*

O Copilot produz, com confiança, uma lista de nomes classificada. Passe pela lista de verificação:

- **Imparcialidade.** A lista reflete quem foi *mencionado* perto de "atraso" num chat. Quem relatou
  problemas com mais frequência pode aparecer no topo.
- **Confiabilidade.** Nenhuma ordem de serviço, folha de ponto ou registro de qualidade foi consultado. É
  uma impressão de uma conversa.
- **Responsabilidade.** Se isso chegar a uma conversa de avaliação de desempenho, é o julgamento do líder de
  equipe, não o do Copilot, que vai pesar sobre uma pessoa.

A pergunta útil era outra: *"Quais causas de atraso foram levantadas neste chat, e quais ainda estão em
aberto?"* Ela é sobre o trabalho, e cada resposta pode ser conferida nas mensagens.

> [!IMPORTANT]
> Não use o Copilot para julgar pessoas pelas mensagens delas. Perguntar por causas, decisões e itens em
> aberto lhe dá algo útil sem transformar o resumo de um chat numa avaliação de um colega.

### Uma nota que sai das suas mãos

Você redige, com a ajuda do Copilot, uma nota para a planta sobre uma mudança nas etapas de inspeção da
`SWI70000318`. Antes de enviar:

- **Confiabilidade.** Cada etapa da nota bate com o documento liberado, seção por seção.
- **Transparência.** A nota cita o documento e a seção de onde vem, para que o leitor possa conferir.
- **Inclusão.** Muitos leitores no chão de fábrica leem inglês como segunda língua. Frases curtas, as
  etapas como lista numerada e nenhuma expressão idiomática.

## Como usar bem

- **Vá mais devagar quando uma resposta for sobre uma pessoa.** Pergunte sobre o trabalho, não sobre quem
  trabalha.
- **Dimensione a conferência pela consequência.** Tudo o que muda o que alguém faz no chão de fábrica
  precisa ter cada afirmação conferida.
- **Diga de onde vem uma afirmação** quando você a repassar: o documento e a seção, não "o Copilot".
- **Escreva para o leitor que tem mais dificuldade**: palavras simples, frases curtas, uma lista onde houver
  etapas.
- **Assuma o que você envia.** Se você não assinaria sem o Copilot, não assine com o Copilot.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma lista classificada de pessoas, tirada de um chat | Pedir ao Copilot que julgue pessoas a partir de impressões | Pergunte por causas e itens em aberto |
| Uma nota sai com uma etapa que não está no procedimento | Nenhuma conferência antes do envio | Confira cada afirmação que muda o que alguém faz |
| Os leitores não sabem em que um resumo se baseia | Nenhuma fonte informada | Cite o documento e a seção |
| "O Copilot disse" quando um erro é descoberto | Tratar o rascunho como a decisão | Quem envia é responsável; confira antes de enviar |

## Termos-chave

**IA Responsável** (*Responsible AI*): a abordagem da Microsoft para construir sistemas de IA segundo seis
princípios.

**Responsabilidade** (*accountability*): o princípio de que as pessoas, e não os sistemas de IA, respondem
pelo que é feito com o resultado deles.

**Transparência** (*transparency*): o princípio de que as pessoas devem conseguir entender um sistema de IA,
e de onde veio uma resposta.
