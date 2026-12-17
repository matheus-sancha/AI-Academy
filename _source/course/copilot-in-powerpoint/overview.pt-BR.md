---
title: Copilot no PowerPoint
intro: Transformar algo que você já escreveu em algo que dá para apresentar — e decidir o que isso deve dizer.
source: 814d092b
---
## Para que serve este módulo

O PowerPoint é onde os documentos da In Company são recontados: um SOP vira um briefing, um procedimento vira
treinamento, um trimestre vira uma análise. Uma apresentação é curta, lida depressa e muitas vezes apresentada
por alguém que não a escreveu. Isso faz dela o lugar onde um pequeno deslize de redação chega a mais pessoas.

O Copilot lê uma apresentação que alguém enviou a você e encontra o slide de que você precisa, e transforma um
documento que você já tem num primeiro rascunho de apresentação, começando pelo roteiro. As duas coisas vêm
com um alerta das perguntas frequentes da Microsoft: o Copilot *"não consegue entender o significado nem
avaliar a exatidão"*. Ele consegue montar slides. Decidir o que eles devem dizer é com você.

Os cinco módulos de aplicativos têm a mesma forma (perguntar, criar, uma especialidade, limites). A
especialidade do PowerPoint é o modelo: o que uma apresentação gerada tira dele, e o que você ainda corrige à
mão.

## Antes de começar

{{module:prompting}} vale para todo pedido deste módulo, principalmente {{topic:clarity}} (diga para quem é a
apresentação) e {{topic:iterate}} (refine o roteiro no chat). {{topic:hallucination}} explica por que uma
apresentação montada a partir de uma descrição inventa. {{module:copilot-in-word}} ensina os mesmos hábitos em
textos mais longos: peça a citação literal e redija a partir de um arquivo.

Reserve cerca de 40 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- perguntar ao Copilot sobre uma apresentação e receber um número de slide e uma citação literal que você
  consegue conferir, e distinguir uma apresentação do documento que ela resume;
- montar um rascunho de apresentação a partir de um documento em vez de uma descrição, e cortá-lo no roteiro,
  antes que exista qualquer slide;
- ler cada slide gerado contra a fonte dele, procurando nomes, papéis e limites;
- dizer o que uma apresentação gerada tira de um modelo (slides de exemplo, espaços reservados, cores e fontes
  do tema) e conferir o que ela não resolve (texto transbordando, imagens, adequação do layout);
- enxugar um rascunho: encontrar o slide que importa, cortar à mão em vez de diminuir a fonte e ler a
  apresentação de ponta a ponta procurando slides que discordam entre si.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído. Veja
o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

Um documento conduz o módulo: o `SOP70000101` *Quality Notification Handling*. Na primeira lição, uma
apresentação de treinamento antiga sobre ele dá uma resposta confiante e desatualizada. Nas três seguintes, o
líder da qualidade transforma o próprio SOP num briefing de seis slides para os supervisores de turno: montado
a partir do arquivo, colocado no modelo da In Company e enxugado até que o ponto principal se destaque. Esse
ponto é quem decide o que acontece com uma peça não conforme: o engenheiro de qualidade designado para a QN.
Só os documentos são usados. Nenhum dado de sistema está envolvido.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. Você pergunta ao Copilot sobre uma apresentação de treinamento: "Quem decide a disposição de uma QN?" Ele responde com clareza. Isso basta para agir?</summary>

Não. Pergunte qual slide diz isso e peça que ele o cite literalmente, depois leia o slide. Mesmo uma resposta
correta só diz o que a apresentação diz, e uma apresentação é o resumo de alguém num momento. Confira a data
da apresentação, e confira o documento que prevalece, aqui o `SOP70000101`, quando a resposta importar. O
Copilot não consegue dizer a você que a apresentação está desatualizada. Releia {{topic:pptask}}.
</details>

<details>
<summary>2. Você referencia o SOP70000101 e, no mesmo prompt, pede "seis slides para supervisores". O roteiro tem onze slides. O que deu errado, e onde você corrige?</summary>

A Microsoft diz que, quando você referencia um arquivo, não pode acrescentar mais instruções no mesmo prompt,
então o público e o tamanho se perderam. Informe-os numa continuação e corte no roteiro: remova *Purpose*,
*Scope* e *References*, junte o que deve ficar junto e depois aprove. Releia {{topic:pptmake}}.
</details>

<details>
<summary>3. Um slide diz "Disposição: acordada entre o supervisor e a qualidade". A apresentação foi montada a partir do SOP. Por que ela ainda pode estar errada?</summary>

Porque os slides comprimem, e a compressão tira ressalvas e nomes. O SOP dá a disposição ao engenheiro de
qualidade designado para a QN; o tópico manteve o assunto e perdeu a pessoa. Montar a partir do arquivo deixa
o conteúdo próximo, não exato. Leia cada slide contra a fonte, papéis e limites primeiro, e restaure a redação
da fonte. Releia {{topic:pptmake}}.
</details>

<details>
<summary>4. Você montou a apresentação a partir do modelo da In Company. O texto passa do fim de um slide, e outro tem uma foto de banco sem relação com o assunto. O modelo não deveria ter cuidado disso?</summary>

Não. O Copilot usa os slides de exemplo, os espaços reservados, as cores e as fontes do tema de um modelo, mas
a Microsoft diz que ele não redimensiona um texto que transborda, e as imagens dele são de banco ou geradas,
então precisam ser conferidas. Corte o texto em vez de diminuí-lo, e apague as imagens que não ajudam. Se os
layouts continuarem saindo simples, talvez o modelo não tenha slides de exemplo; avise o responsável por ele.
Releia {{topic:pptbrand}}.
</details>

<details>
<summary>5. Você usa a reescrita que condensa o texto (*Condense*) num slide, e ele fica melhor. O slide 3 lista três níveis de prioridade; um fluxograma no slide 5 mostra quatro. O Copilot não apontou nenhuma das duas mudanças. Por quê, e o que você faz?</summary>

O Copilot não consegue entender o significado nem avaliar a exatidão, então ele não confere um slide contra o
outro.

<!-- unknown since=2026-12 -->
E as ferramentas de reescrita dele trabalham em caixas de texto inteiras e pulam as formas, então
**Condensar** (*Condense*) pode ter suavizado um limite enquanto o fluxograma nem foi tocado. Compare o que
**Condensar** (*Condense*) mudou com o SOP, corrija você mesmo o diagrama e leia a apresentação inteira de
ponta a ponta antes que alguém a apresente.
<!-- /unknown -->

Releia {{topic:pptlimits}}.
</details>
