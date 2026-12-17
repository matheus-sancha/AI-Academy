---
title: Copilot no Word
intro: Ler, redigir e reescrever documentos longos — o aplicativo em que os resumos do Copilot mais valem a pena.
source: 22efe287
---
## Para que serve este módulo

O Word é onde ficam os documentos longos da In Company: instruções de trabalho, SOPs, relatórios, as notas
que as pessoas escrevem sobre eles. É também onde os resumos do Copilot mais valem a pena, porque o custo de
ler vinte páginas para encontrar uma etapa é real.

Este módulo trata de usar o Copilot *dentro* do documento que você tem aberto. O Copilot Chat ajuda quando
você não sabe qual documento tem a resposta. O Copilot no Word ajuda quando você já sabe: perguntando sobre
ele, redigindo a partir dele, reformulando-o e começando um novo documento controlado pelo modelo.

Os cinco módulos de aplicativos têm a mesma forma (perguntar, criar, uma especialidade, limites). A
especialidade do Word é o modelo controlado, onde uma estrutura obrigatória encontra um rascunho gerado.

## Antes de começar

{{module:prompting}} vale para todo pedido deste módulo, principalmente {{topic:clarity}} e
{{topic:decompose}}. {{topic:hallucination}} explica por que as lições insistem em pedir uma citação literal
em vez de uma paráfrase. {{module:copilot-chat}} é por onde começar quando você ainda não sabe de qual
documento precisa.

Reserve cerca de 40 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- perguntar ao Copilot sobre o documento aberto e receber uma citação literal e um número de seção que você
  consegue conferir;
- distinguir um resumo com base no qual você pode agir de um que só diz onde procurar;
- redigir a partir de um arquivo referenciado em vez de uma descrição, e reformular um texto sem perder uma
  ressalva;
- preencher um modelo controlado uma seção de cada vez, mantendo a estrutura dele, e tratar o resultado
  como um rascunho, não como uma revisão liberada;
- dizer onde o Copilot no Word fica fraco (tamanho, idioma, formatação, controle de alterações) e conferir
  você mesmo esses pontos.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído. Veja
o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

Dois documentos conduzem o módulo. A instrução de trabalho `SWI70000318`, *Cladding Preparation and
Inspection*, é resumida, questionada, usada como base de rascunhos e revisada: a seção 5 dela exige um
revestimento com *"não menos que 3,0 mm em todos os pontos de medição"*, e o fim da frase, *em todos os pontos
de medição*, é o tipo de detalhe que uma paráfrase perde. O `GWI70000027`, o *Controlled Document Authoring
Template*, é por onde começa uma nova Local Work Instruction, preenchida uma seção de cada vez.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. O resumo no topo da SWI70000318 diz "espessura mínima do revestimento de 3,0 mm". As leituras de um furo têm média de 3,1 mm, com uma de 2,8 mm. Você pode aprová-lo com base no resumo?</summary>

Não. O resumo é uma indicação, não o requisito. A seção 5 diz *"não menos que 3,0 mm em todos os pontos de
medição"*, então uma leitura de 2,8 mm reprova, qualquer que seja a média. O resumo não estava errado; ele
parafraseou e perdeu a ressalva que decide este caso. Peça ao Copilot que cite a frase literalmente e diga a
seção, e depois leia-a no próprio lugar. Releia {{topic:wordask}}.
</details>

<details>
<summary>2. Você pergunta ao Copilot no Word "esta é a revisão vigente?" e ele diz que sim, revisão B. O que ele de fato disse a você?</summary>

Só o que o arquivo diz sobre si mesmo. O Copilot lê a letra da revisão impressa no documento que você tem
aberto. Se for uma cópia antiga salva, ele vai continuar dizendo revisão B depois que a revisão C for
liberada. Qual revisão está liberada é um fato do registro de liberação, não deste arquivo. Confira lá.
Releia {{topic:wordask}}.
</details>

<details>
<summary>3. Um colega redigiu uma nota para novos operadores com "escreva uma nota sobre a inspeção do revestimento", e ela dá uma espessura mínima de 2,5 mm. O que deu errado, e qual é o prompt melhor?</summary>

Nada fundamentou o rascunho, então o modelo escreveu um número provável em vez do número da In Company.
Redija a partir da fonte: referencie a `SWI70000318` com **/**, diga quais são as seções e escreva *mantenha
cada número como está e não acrescente requisitos*. Depois confira mesmo assim cada número contra o
documento. Reformular um texto que você forneceu é ainda mais forte, porque o conteúdo já é seu. Releia
{{topic:wordmake}}.
</details>

<details>
<summary>4. Você abre o GWI70000027 e pede ao Copilot para "escrever uma Local Work Instruction para registrar a espessura do revestimento". Parece pronta. O que há de errado com ela, mesmo que cada frase esteja correta?</summary>

Duas coisas. Você pediu o documento inteiro, então o Copilot escolheu os títulos e a ordem, e os revisores
leem contra a estrutura do modelo. Preencha uma seção por prompt e diga a ele para manter os títulos. E ela
*parece* pronta, mas é um rascunho: sem número de documento, sem letra de revisão, sem aprovação. Ela passa
pela mesma revisão que qualquer coisa que você digitou, e as seções *References* e *Revision history* precisam
ser conferidas ou ficar em branco. Releia {{topic:wordtemplate}}.
</details>

<details>
<summary>5. Você está revisando um rascunho da revisão C da SWI70000318 com o controle de alterações ligado. Deve perguntar ao Copilot "o que mudou nesta revisão?"</summary>

Não como a sua resposta a essa pergunta. A Microsoft não documenta como o Copilot no Word trata o controle de
alterações, então você não tem como saber se ele leu uma exclusão como removida, como ainda presente, ou se a
leu de fato. Use as próprias ferramentas de revisão do Word para ver o que mudou, pergunte ao Copilot sobre
uma seção de cada vez e leia você mesmo os limites alterados. Releia {{topic:wordlimits}}.
</details>
