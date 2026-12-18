---
title: Onde o Copilot no PowerPoint deixa a desejar
source: 27b34aa5
---
## TL;DR

O Copilot no PowerPoint não consegue dizer qual slide importa. A Microsoft diz que ele *"não consegue entender
o significado nem avaliar a exatidão"*, então os slides dele saem com o mesmo peso, muitas vezes prolixos, e
sem conferência de um contra o outro. As ferramentas de reescrita dele trabalham em caixas de texto inteiras e
pulam as formas. Ele se sai melhor em inglês. Trate uma apresentação gerada como um rascunho a enxugar, nunca
como uma apresentação pronta para apresentar.

## Por que isso importa

Um parágrafo um pouco errado num documento do Word é relido; um slide um pouco errado é dito em voz alta para
uma sala, muitas vezes por alguém que não o escreveu. Cada limite abaixo termina no mesmo lugar: alguém que
entende o conteúdo precisa decidir para que serve a apresentação, e cortá-la até isso.

## Como funciona

### Ele não sabe o que importa

As perguntas frequentes da Microsoft: o Copilot dá a você *"um ponto de partida"*, mas o que ele gera *"pode
ser impreciso ou inadequado. Ele não consegue entender o significado nem avaliar a exatidão, então não deixe
de ler o que ele escreve e use o seu julgamento."*

Numa apresentação, isso aparece de três formas:

- **Peso igual.** O slide de que a plateia precisa se lembrar recebe os mesmos seis tópicos que o slide que
  ela pode pular.
- **Prolixidade.** Os slides levam mais texto do que alguém consegue ler enquanto escuta.
- **Nenhuma conferência cruzada.** Nada avisa você quando um slide contradiz outro, ou quando um diagrama
  discorda do texto ao lado dele.

<!-- verified tenant=2026-10 -->
A Microsoft não diz se o Copilot lê o conteúdo de gráficos, diagramas ou imagens quando escreve ou responde
sobre uma apresentação.
<!-- /verified -->

### As ferramentas de reescrita têm limites

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Selecione uma caixa de texto e o Copilot oferece **Reescrita automática** (*Auto-rewrite*), **Condensar**
(*Condense*) e **Tornar profissional** (*Make professional*). Elas trabalham **só em caixas de texto, não em
formas**, e na **caixa inteira**: você não consegue reescrever um tópico dentro dela. O caminho foi conferido
na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

<!-- unknown since=2026-12 -->
Então um diagrama de processo desenhado com formas fica intocado, e **Condensar** (*Condense*) numa caixa com
seis tópicos reescreve os seis, inclusive o que tem o limite. Confira o que mudou antes de manter.
<!-- /unknown -->

### Outros limites que vale conhecer

- **Tamanho.** O Copilot só consegue processar um certo número de palavras por prompt. A Microsoft não dá o
  número.
- **Transbordamento.** O texto gerado não é reduzido para caber na caixa ({{topic:pptbrand}}).
- **Idioma.** A Microsoft diz que a qualidade é maior em inglês e varia nos outros idiomas. Um documento de
  origem em português pode dar um rascunho mais fraco.

## Na prática na In Company

O briefing do `SOP70000101` para os supervisores de turno está montado e dentro da identidade visual
({{topic:pptmake}}, {{topic:pptbrand}}). Antes que alguém o apresente, o líder da qualidade o enxuga.

**Encontre o slide que importa.** O briefing existe para dizer quem decide uma disposição. Esse slide tem seis
tópicos, como todos os outros. Corte-o para uma frase, a do próprio SOP, e faça dele o slide de que as pessoas
se lembram.

<!-- unknown since=2026-12 -->
**Corte as palavras.** **Condensar** (*Condense*) no slide 2, *Quando abrir uma QN*, encurta os cinco tópicos,
e *"no máximo até o fim do turno"* vira *"prontamente"*. Desfaça e corte à mão, mantendo a redação do SOP para
o prazo.
<!-- /unknown -->

**Leia de um slide para outro.** O slide 3 lista três níveis de prioridade. O fluxograma do slide 5, desenhado
com formas, ainda mostra quatro, de um rascunho antigo que o líder da qualidade colou ali. O Copilot não
apontou nada. Uma pessoa que lê a apresentação de ponta a ponta percebe.

**Ensaie uma vez.** Leia as anotações do orador em voz alta. Uma frase que não sobreviveria a um *"quem
disse?"* sai.

## Como usar bem

- **Decida para que serve a apresentação** antes de editá-la, e dê peso a esse slide.
- **Confira o que uma reescrita mudou**, principalmente limites, prazos e nomes.
- **Leia a apresentação de ponta a ponta** procurando slides, diagramas e anotações que discordam entre si.
- **Edite você mesmo os diagramas.** As ferramentas de reescrita do Copilot pulam as formas.

## Prompts para experimentar

Todos começam pelo briefing do `SOP70000101`.

<!-- unknown since=2026-12 -->
Que o Copilot edita um slide que você indica pelo número, quando você pede no painel. Se ele não editar, edite
você mesmo esse slide.
<!-- /unknown -->

### Uma reescrita suaviza o prazo (antes e depois)

**Prompt fraco:**

```text
Deixe o slide 2 mais curto.
```

**Resultado:** três tópicos, e *"no máximo até o fim do turno"* tinha virado *"prontamente"*.

**Prompt melhorado:**

```text
Encurte o slide 2 para três tópicos. Mantenha "not later than the end of the shift" palavra por palavra, e não mude nenhum prazo, papel ou número.
```

**Confira:** o prazo contra o SOP.

### Nada confere um slide contra o outro

```text
Numa tabela, liste cada número e cada papel citados em cada slide, com o número do slide.
```

**Confira:** a tabela contra o SOP. Depois leia você mesmo os diagramas: o fluxograma do slide 5 é desenhado
com formas, e a tabela pode deixá-lo de fora.

### Peso igual: quem escolhe o slide é você

```text
Transforme o slide 4 numa única frase: "A disposição cabe ao engenheiro de qualidade designado para a QN." Remova os outros tópicos dele e mantenha o título.
```

**Confira:** o slide 4 diz exatamente isso, e nada mais mudou.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Todos os slides parecem igualmente importantes | O Copilot não consegue julgar o significado | Escolha o slide principal e dê peso a ele |
| *"No máximo até o fim do turno"* virou *"prontamente"* | **Condensar** (*Condense*) reescreveu a caixa inteira | Desfaça; corte à mão, mantendo a redação da fonte |
| Um diagrama discorda do texto | Nada confere um slide contra o outro, e a reescrita pula as formas | Leia a apresentação de ponta a ponta; corrija você mesmo o diagrama |
| Um rascunho fraco a partir de um documento em português | A qualidade é maior em inglês | Conte com mais edição, ou trabalhe a partir de uma fonte em inglês, se houver |
<!-- /unknown -->

## Termos-chave

<!-- unknown since=2026-12 -->
**Condensar** (*Condense*): uma reescrita do Copilot que encurta o texto de uma caixa de texto selecionada.
<!-- /unknown -->

**Caixa de texto versus forma**: a reescrita do Copilot trabalha em caixas de texto, não no texto dentro de
formas, como as caixas de um fluxograma.

**Peso igual**: todos os slides com a mesma quantidade de texto e de ênfase, qualquer que seja a importância
deles.
