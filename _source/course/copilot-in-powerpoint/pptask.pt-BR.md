---
title: Perguntando sobre uma apresentação
source: fd40637e
---
## TL;DR

O Copilot no PowerPoint consegue resumir uma apresentação que alguém enviou a você e responder a perguntas
sobre o que há nela. Peça o slide, não só a resposta, e depois vá até esse slide e leia-o. E lembre-se do que
é uma apresentação: a forma como alguém apresentou um documento, não o próprio documento.

## Por que isso importa

Apresentações circulam. Uma apresentação de treinamento continua sendo encaminhada a recém-contratados muito
tempo depois de o procedimento por trás dela ter mudado, e o Copilot responde a partir dela com fluência, sem
nenhum sinal de que ela está desatualizada. As perguntas frequentes da Microsoft dizem que o Copilot *"não
consegue entender o significado nem avaliar a exatidão"*. Então uma resposta sobre uma apresentação é uma
afirmação sobre o que a apresentação diz. Se a apresentação está certa é outra pergunta, e ela é sua
({{topic:hallucination}}).

## Como funciona

### Onde encontrá-lo

<!-- verified tenant=2026-10 -->
Abra a apresentação e selecione o ícone do **Copilot**. O painel do Copilot abre ao lado dos slides. Digite um
pedido: *"Resuma esta apresentação"*, ou uma pergunta sobre o conteúdo dela.
<!-- /verified -->

Para uma apresentação que você já tem, a Microsoft lista duas coisas: um **resumo** da apresentação e
**respostas a perguntas** sobre o conteúdo dela.

### O que ele lê

<!-- verified tenant=2026-10 -->
As páginas da Microsoft sobre o Copilot no PowerPoint não dizem se ele lê as **anotações do orador**, o texto
dentro de **gráficos e tabelas** ou qualquer coisa mostrada só numa **imagem**, como a captura de tela de um
formulário. Elas também não dizem como uma apresentação muito longa é tratada, além de um limite de quantas
palavras o Copilot consegue processar por prompt.
<!-- /verified -->

Trate o texto dos slides como o que o Copilot com certeza leu. Se o ponto que você procura pode estar num
gráfico, numa captura de tela ou nas anotações, olhe lá você mesmo.

### Três formas de perguntar

| Você pede | Você recebe | Como conferir |
|---|---|---|
| *"Resuma esta apresentação"* | Uma visão geral curta | O mais fraco. Um resumo decide por você o que importava |
| *"Que slide cobre X? Informe o número e o título do slide"* | Uma indicação | Vá até o slide e leia-o |
| *"O que a apresentação diz sobre X? Cite literalmente e informe o slide"* | Uma citação e um lugar | Encontre a citação no slide; compare palavra por palavra |

Use a segunda e a terceira: o slide ou diz aquilo, ou não diz. É o hábito do Word ({{topic:wordask}}): a
citação literal, não a ideia geral.

## Na prática na In Company

Um supervisor novo recebe a apresentação de treinamento da equipe da qualidade sobre o tratamento de
notificações de qualidade, com 38 slides, e quer saber uma coisa: quem decide o que acontece com uma peça não
conforme.

A pergunta rápida:

> *Quem decide a disposição de uma QN?*

O Copilot responde *"o supervisor de produção, depois de uma análise com o engenheiro de qualidade"*.

A pergunta melhor pergunta onde:

> *Que slide diz quem decide a disposição de uma QN? Informe o número e o título do slide, e cite a frase
> literalmente.*

O Copilot aponta o slide 23, *Roles*. A frase citada está lá. Agora olhe o slide de título da apresentação:
ele é de três anos atrás. O documento controlado é o `SOP70000101` *Quality Notification Handling*, e a
revisão vigente dele dá a disposição ao **engenheiro de qualidade designado para a QN**. A apresentação se
afastou do procedimento. O Copilot leu a apresentação fielmente. O problema era a apresentação.

Então o supervisor segue o `SOP70000101` e avisa o responsável pela apresentação que o slide 23 está
desatualizado.

## Como usar bem

- **Peça o número do slide e uma citação literal**, não só uma resposta. Depois vá ler o slide.
- **Olhe a data e o responsável pela apresentação.** Uma apresentação é uma cópia do entendimento de alguém
  num momento.
- **Confira o documento que prevalece** quando a resposta importar. Uma apresentação sobre um procedimento não
  é o procedimento.
- **Pergunte "isso está na apresentação?"** antes de perguntar o que ela diz. *"Esta apresentação menciona
  concessões? Se não mencionar, diga isso"* torna visível um assunto que falta, em vez de deixá-lo ser
  preenchido.

## Prompts para experimentar

Todos começam com a apresentação de treinamento sobre QNs aberta, com o painel do Copilot ao lado.

### Uma indicação que você consegue conferir (antes e depois)

**Prompt fraco:**

```text
Quantos níveis de prioridade uma QN tem?
```

**O que voltou:** *"Quatro"*, sem citar nenhum slide.

**Prompt melhorado:**

```text
Que slide lista os níveis de prioridade de uma QN? Informe o número e o título do slide, e cite a lista literalmente.
```

**Confira:** o slide diz quatro. O `SOP70000101`, em *Priority*, dá três. Siga o SOP.

### De quando é esta apresentação?

```text
Que data e que responsável esta apresentação mostra? Cite literalmente o slide de título. Se a apresentação não disser, diga isso.
```

**Confira:** o slide de título, você mesmo. Não ter data é um motivo para ir direto ao SOP.

### Todos os slides sobre um assunto

```text
Liste todos os slides que mencionam o engenheiro de qualidade, com o número e o título de cada um, e cite a frase literalmente.
```

**Confira:** abra cada um deles e leia você mesmo os gráficos, as imagens e as anotações.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma resposta confiante que o procedimento contradiz | A apresentação está desatualizada, e o Copilot não tem como saber | Confira o documento controlado; avise o responsável pela apresentação |
| *"A apresentação não diz"* sobre um valor que você consegue ver num gráfico | A Microsoft não documenta se o conteúdo dos gráficos é lido | Leia você mesmo o gráfico |
| Uma resposta que você não encontra em nenhum slide | Ela veio das anotações, ou foi inventada | Peça o slide e uma citação literal; se nenhum dos dois existir, não a use |

## Termos-chave

**Apresentação** (*deck*): uma apresentação do PowerPoint, o arquivo de slides.

**Anotações do orador** (*speaker notes*): o texto embaixo de cada slide que o apresentador vê e a plateia
não.

**Documento que prevalece** (*governing document*): o documento controlado que uma apresentação resume, como
um SOP. Onde os dois divergem, ele prevalece.
