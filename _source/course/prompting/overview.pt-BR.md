---
title: Como escrever prompts
intro: Escrever pedidos que recebem respostas previsíveis: a única habilidade que compensa em todas as ferramentas deste curso.
source: a240fe6d
---
## Para que serve este módulo

A forma como você pede decide boa parte do que você recebe. O mesmo Copilot, com o mesmo documento, pode
devolver um parágrafo genérico que chuta, ou um resumo de cinco linhas que diz exatamente o que o documento
afirma e marca o que ele não diz. A diferença é o prompt, e escrever um bom prompt é uma habilidade que você
aprende numa tarde e usa em todas as ferramentas deste curso.

Este módulo cobre essa habilidade em seis partes: as camadas que todo pedido tem, o que dizer num pedido,
mostrar um exemplo em vez de descrevê-lo, dizer o formato da resposta, dividir um trabalho grande em etapas
e melhorar um prompt testando-o. Nada disso tem a ver com frases mágicas. Tudo tem a ver com deixar o
Copilot adivinhar o mínimo possível, e fazer com que aquilo que ele ainda errar fique fácil de ver.

Tudo aqui funciona igual no Copilot Chat e nos aplicativos do Office. O que o Copilot consegue *alcançar*
é assunto do próximo módulo.

## Antes de começar

{{module:how-copilot-works}}. Este módulo volta o tempo todo às três ideias dele: o modelo escreve o que é
provável, trabalha só a partir do que está à frente dele e preenche lacunas com invenções plausíveis. Cada
técnica abaixo é uma forma de agir sobre uma delas.

Reserve cerca de uma hora.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- dizer qual camada de um pedido (instruções permanentes, contexto ou a sua mensagem) está causando uma
  resposta ruim;
- transformar um pedido vago num pedido que declara o objetivo, o contexto, a fonte e as expectativas;
- usar um exemplo curto para acertar o formato de uma resposta, e perceber quando os detalhes do exemplo
  vazam para ela;
- pedir uma resposta num formato definido que mostre as próprias lacunas;
- dividir um trabalho em etapas que você confere uma de cada vez;
- testar um prompt em vários casos antes de confiar nele, e guardar a versão que se sustenta.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído. Veja
o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

Um único pedido atravessa as seis lições: *"Resuma esta QN"*, sobre a notificação de qualidade
`300001234`, porosidade encontrada no revestimento de uma unidade de árvore de natal molhada. Cada lição o
melhora de um jeito, até ele virar um prompt que você poderia entregar a qualquer supervisor: escrito para
um público definido, preso ao texto da própria QN, organizado em cinco títulos com um lugar para o que não
se sabe, executado em etapas conferidas quando alimenta uma mensagem, e testado em QNs mais difíceis do que
a primeira.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. Toda resposta que o Copilot dá volta em tópicos secos, mesmo quando você pede um parágrafo para colar num relatório. Reformular o pedido não ajudou. Onde você procura?</summary>

Nas **instruções permanentes**, e em especial em qualquer instrução personalizada que você mesmo definiu.
Uma preferência como *"responda de forma curta e use tópicos"* vale para todos os chats, então molda as
respostas muito depois de você ter esquecido que a escreveu. Reformular o pedido não corrige uma falha em
outra camada. Sobreponha a preferência na mensagem, só para esta resposta, ou mude a configuração se ela
não servir mais para você. Releia {{topic:anatomy}}.
</details>

<details>
<summary>2. Você pede o resumo de uma notificação de qualidade, e a resposta traz uma causa provável que a QN nunca menciona. Quais duas adições ao prompt tornam isso menos provável?</summary>

Uma **fonte** e uma **saída**. *"Use só o texto da QN"* diz de onde a resposta tem de vir, e *"se a QN não
disser algo, escreva 'não informado'"* dá a ele algo para escrever que não seja um chute. Sem isso, uma
causa provável é exatamente o que um resumo de defeito costuma conter, então é a coisa mais provável de ser
escrita. Um modelo melhor ou uma redação mais educada não muda isso. Releia {{topic:clarity}}.
</details>

<details>
<summary>3. Você cola um resumo que escreveu à mão como exemplo do layout que quer. A nova resposta tem o layout certo, e uma das linhas é idêntica, palavra por palavra, à do seu exemplo. O que aconteceu, e o que você faz?</summary>

O modelo copiou o **conteúdo** do exemplo, além do padrão. Isso é vazamento do exemplo, e acontece porque
tudo no exemplo parece fazer parte do que você quer. Identifique o exemplo como um caso diferente e diga o
que aproveitar dele (só o layout), depois confira a resposta em busca de detalhes que vieram do exemplo, e
não da fonte. Se um exemplo é copiado ao pé da letra, um segundo com conteúdo diferente ajuda. Releia
{{topic:fewshot}}.
</details>

<details>
<summary>4. Você precisa de um resumo para uma reunião e de uma mensagem para um planejador, a partir da mesma QN. Por que pedir os dois num só prompt é mais arriscado do que pedir em etapas, mesmo que a resposta única esteja bem escrita?</summary>

Porque uma resposta combinada e fluente não lhe dá nada com que conferi-la. Uma data ou um responsável pode
ser preenchido porque mensagens assim costumam ter um, e nada mostra de onde veio. Em etapas, você primeiro
recebe os fatos como uma lista, com a frase de onde cada um saiu, confere essa lista e monta o resumo e a
mensagem só a partir dela. Um erro flagrado na primeira etapa nunca chega à mensagem. Estar bem escrito não
é o mesmo que estar certo. Releia {{topic:decompose}}, e {{topic:output}} para pedir as citações.
</details>

<details>
<summary>5. O seu prompt de resumo de QN funcionou perfeitamente nas últimas três QNs em que você o usou. Um colega quer compartilhá-lo com todos os supervisores. O que você faz primeiro?</summary>

Teste-o em casos **diferentes** daqueles para os quais ele foi escrito, principalmente um em que a QN não tem
o que o prompt pede, como uma descrição de uma linha só. Três boas execuções em QNs típicas mostram que ele
funciona em QNs típicas. Casos com pouca informação ou incomuns são onde um título convida a inventar
conteúdo. Se ele falhar, mude uma coisa de cada vez, rode todos os casos de novo e guarde a versão que se
sustenta, com uma anotação do motivo de cada mudança. Releia {{topic:iterate}}.
</details>
