---
title: Transformando um documento em apresentação
source: f949bf37
---
## TL;DR

O melhor uso do Copilot no PowerPoint é um primeiro rascunho montado **a partir de um documento que você já
tem**, não a partir de uma descrição de uma linha. O Copilot mostra um **roteiro** (*outline*) antes de criar
qualquer slide, e esse é o lugar mais barato para cortar. Conte com cortes: uma apresentação em rascunho é
generosa em slides e econômica em critério sobre quais importam.

## Por que isso importa

Uma apresentação feita a partir de uma descrição tem o mesmo problema de um rascunho do Word feito assim
({{topic:wordmake}}): o modelo escreve o que é *provável* ({{topic:llm}}), e um procedimento provável não é o
procedimento da In Company. Começar pelo documento resolve a maior parte disso. O que sobra é mais sutil: os
slides comprimem, e é na compressão que uma ressalva ou um nome some sem alarde.

## Como funciona

### Começando uma apresentação

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
No PowerPoint para desktop, abra uma apresentação nova (de preferência a partir do modelo da sua
organização; veja {{topic:pptbrand}}) e selecione o ícone do **Copilot**. Escolha **Adicionar conteúdo**
(*Add content*), depois **Modo Agente** (*Agent Mode*), e descreva a apresentação que você quer, ou
referencie o arquivo a partir do qual montá-la. O Copilot pode fazer perguntas antes, como quem é o público e
que estilo você quer. Depois ele mostra um **roteiro**, que você pode refinar no chat. Só quando você o
aprova ele gera os slides. O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### A partir de um arquivo

A Microsoft diz a partir do que ele consegue montar: um documento do **Word** e, onde for oferecido, um
**PDF**. As observações dela sobre como fazer isso bem:

<!-- verified tenant=2026-10 -->
- **Um arquivo de cada vez.** Uma apresentação é montada a partir de um único arquivo.
- **Documentos do Word funcionam melhor com menos de 24 MB.**
- **Títulos ajudam.** Um documento que usa os estilos de título do Word dá ao Copilot a estrutura dele.
- **Quando você referencia um arquivo, não pode acrescentar mais instruções no mesmo prompt.** Diga o
  público, o tamanho e a ênfase depois, ao refinar o roteiro.
- **Você precisa ter permissão para abrir o arquivo.**
<!-- /verified -->

### O roteiro é o ponto de controle

| Etapa | O que você pode mudar | Custo de uma mudança |
|---|---|---|
| Roteiro | Quais slides existem, a ordem e os títulos deles | Uma frase no chat |
| Slides | Redação, layout, imagens | Slide por slide |
| Apresentado | Nada | Tudo aquilo em que a plateia acreditou |

## Na prática na In Company

O líder da qualidade pede um briefing curto para os supervisores de turno sobre o `SOP70000101` *Quality
Notification Handling*: quando abrir uma QN, como a prioridade dela é definida e quem decide o que acontece
com a peça.

Abra uma apresentação nova a partir do modelo da In Company, abra o Copilot e referencie o `SOP70000101`. O
Copilot pergunta para quem é a apresentação. Responda no chat:

> *Supervisores de turno. No máximo seis slides: quando abrir uma QN, como a prioridade é definida, quem
> decide a disposição e onde encontrar o SOP completo. Mantenha a redação do SOP para papéis e prioridades.*

O primeiro roteiro tem onze slides, um por seção do SOP, incluindo *Purpose*, *Scope* e *References*. Corte-os
no chat: *"Remova Purpose, Scope, Definitions e References. Junte Raising a QN e Recording the defect."*
Sobram seis títulos. Aprove-os.

Agora leia cada slide contra o SOP. O slide 4 diz *"Disposição: acordada entre o supervisor e a qualidade"*. O
SOP diz que a disposição cabe ao **engenheiro de qualidade designado para a QN**. O tópico manteve o assunto e
perdeu a pessoa. Corrija à mão, com as palavras do SOP.

O último slide manda as pessoas para a fonte: *"O `SOP70000101` prevalece. Este briefing não o substitui."*

## Como usar bem

- **Monte a partir do documento**, não de uma descrição, sempre que o documento existir.
- **Leia cada slide contra a fonte**: nomes, papéis, números e limites primeiro.
- **Termine com o documento que prevalece.** Um briefing resume; quem manda é o SOP.

## Prompts para experimentar

### Uma conversa de início de turno a partir de uma instrução de trabalho (antes e depois)

<!-- unknown since=2026-12 -->
**Ponto de partida:** uma apresentação nova no **Modo Agente** (*Agent Mode*), com a cópia em Word da
`SWI70000318` referenciada. O Copilot pergunta para quem é.
<!-- /unknown -->

**Prompt fraco:**

```text
Novos operadores.
```

**O que voltou:** um roteiro de doze slides, um por seção, incluindo *Revision history*.

**Prompt melhorado:**

```text
Novos operadores de revestimento, para uma conversa de dez minutos. No máximo cinco slides: preparação, a verificação da espessura do revestimento, a inspeção visual e por líquido penetrante, e onde encontrar a SWI70000318. Mantenha cada limite exatamente como o documento o escreve.
```

**Confira:** cada limite dos slides contra as seções 5 e 5.2.

### Corte no roteiro

**Ponto de partida:** um roteiro que o Copilot propôs.

```text
Remova todo slide que não trate do que o público faz. Junte os slides que repetem um ponto. Mostre o novo roteiro antes de criar qualquer slide.
```

**Confira:** os títulos, antes de aprovar.

### Anotações do orador que alguém vai ler em voz alta

**Ponto de partida:** a apresentação gerada.

<!-- unknown since=2026-12 -->
Que o Copilot escreve anotações para uma apresentação que ele já montou, quando você pede no painel. Se ele
não escrever, escreva-as você mesmo.
<!-- /unknown -->

```text
Escreva anotações do orador para cada slide, com no máximo duas frases, usando só o que o slide diz. Não acrescente números, nomes nem referências a documentos.
```

**Confira:** leia cada anotação em voz alta, comparando-a com o slide dela.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Um slide por seção, incluindo *Scope* e *References* | O roteiro espelha a estrutura do documento | Corte e junte no chat antes de aprovar |
| *"Acordada entre o supervisor e a qualidade"* | A compressão tirou quem decide | Restaure a redação da fonte para papéis e limites |
| As suas instruções foram ignoradas | Elas estavam no mesmo prompt da referência ao arquivo | Referencie o arquivo e depois dê as instruções numa continuação |

## Termos-chave

**Roteiro** (*outline*): a lista de títulos de slides que o Copilot propõe antes de gerar qualquer slide.

<!-- unknown since=2026-12 -->
**Modo Agente** (*Agent Mode*): o modo do Copilot no PowerPoint que planeja uma apresentação com você,
primeiro o roteiro, e depois a monta.
<!-- /unknown -->

**Apresentação de briefing** (*briefing deck*): uma apresentação curta que resume um documento para um público
e remete de volta a ele.
