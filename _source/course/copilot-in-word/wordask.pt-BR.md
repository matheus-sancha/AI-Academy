---
title: Perguntando sobre o documento que você tem aberto
source: 788c98c1
---
## TL;DR

O Copilot no Word responde a perguntas sobre o documento que você tem aberto: o que ele cobre, onde um
requisito está escrito, o que uma seção pede de você. Ele lê o arquivo inteiro, mas responde com as próprias
palavras, e uma paráfrase de um procedimento não é o procedimento. Faça perguntas específicas, peça que ele
cite literalmente o trecho e diga a seção, e leia você mesmo esse trecho antes de agir com base nele.

## Por que isso importa

Documentos controlados são longos, e você normalmente precisa de uma etapa deles. O Copilot no Word leva você
rapidamente à página certa. Ele não é tão bom em dizer exatamente o que essa página diz. Um resumo que tira *"em
todos os pontos de medição"* de um critério de aceitação continua se lendo perfeitamente bem, e muda o que é
aceito.

## Como funciona

### Onde encontrá-lo

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Abra o documento e selecione o botão **Copilot** no canto da página. O Copilot abre num painel ao lado do
documento, num modo que pode editá-lo; selecione **Somente chat** (*Chat only*) quando quiser respostas sem
alterações. Alguns documentos também abrem com um resumo no topo: dependendo das configurações da sua
organização, o Word gera um automaticamente para arquivos de pelo menos 200 palavras salvos no OneDrive ou no
SharePoint. Selecione **Ver mais** (*View more*) para lê-lo inteiro, ou **Resumo** (*Summary*) para gerar um
você mesmo. O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### A partir do que ele responde

O documento aberto é o contexto ({{topic:context}}) e, a menos que você traga outro arquivo, é tudo o que o
Copilot lê. A Microsoft diz que ele leva o documento inteiro em conta, mas **nem sempre cita o conteúdo do
final**, então um ponto perto do fim pode chegar sem citação. Pergunte se é a revisão vigente, e ele só
consegue ler a letra da revisão impressa no arquivo.

### Três tipos de pergunta

| Você pede | Você recebe | Quanto confiar |
|---|---|---|
| **Resumir:** *"Resuma isto em cinco tópicos."* | A ideia geral | O suficiente para decidir o que ler. Nunca o suficiente para agir |
| **Localizar:** *"Que seção cobre isto? Cite a frase literalmente."* | Uma indicação e uma citação | Bom, porque você consegue conferir em segundos |
| **Julgar:** *"Uma leitura de 2,8 mm é aceitável?"* | Um veredicto | O mais fraco. Peça a citação e decida você |

Pedir uma citação literal em vez de uma paráfrase é o hábito de {{topic:hallucination}}: uma citação ou está
no documento, ou não está.

## Na prática na In Company

### Resumindo a `SWI70000318`

Você abre a cópia em Word da instrução de trabalho `SWI70000318`, *Cladding Preparation and Inspection*. O
resumo no topo traz cinco tópicos, e um deles diz *"Confira a espessura final do revestimento contra o mínimo
da seção 5."*

<!-- unknown since=2026-12 -->
Agora faça a pergunta específica, no modo **Somente chat** (*Chat only*):
<!-- /unknown -->

> *Que seção dá a espessura mínima do revestimento nos furos dos corpos de válvula XT? Cite a frase
> literalmente e informe o número da seção.*

O Copilot aponta a seção 5 e cita: *"não menos que 3,0 mm em todos os pontos de medição."* Vá à seção 5 e leia
a frase no próprio lugar. *Em todos os pontos de medição* é o requisito: um furo cujas leituras têm média de
3,1 mm, com uma de 2,8 mm, não passa. Uma resposta dizendo *"espessura mínima de 3,0 mm"* não estava errada.
Só não era suficiente para você assinar com base nela. O Copilot encontrou a regra; aplicá-la é com você,
porque é você quem assina o registro de inspeção.

## Como usar bem

- **Abra o documento que você quer.** Esse arquivo é a fonte.
- **Peça o número da seção e as palavras exatas.** Depois leia-as no próprio lugar.
- **Leia o resumo como um sumário.** Ele diz aonde ir, não o que está escrito.
- **Confira a revisão fora do Copilot.** O que o próprio arquivo diz sobre isso não é prova.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
Todos começam com a `SWI70000318` aberta no Word, com o painel em **Somente chat** (*Chat only*).
<!-- /unknown -->

### Todos os limites, com aquilo a que se aplicam (antes e depois)

**Prompt fraco:**

```text
Qual é o limite para indicações?
```

**Resultado:** um único valor, 1,5 mm, e nenhuma palavra sobre a que superfície ele se aplica.

**Prompt melhorado:**

```text
A seção 5.2 dá limites para indicações em superfícies revestidas. Cite cada limite literalmente, com a superfície a que ele se aplica e a tabela em que está.
```

**Confira:** as duas tabelas da seção 5.2, no próprio lugar: 0,8 mm nas superfícies de vedação, 1,5 mm nas que
não são de vedação.

### Está no documento?

```text
Este documento tem um apêndice B? Se não tiver, diga isso. Não descreva o que um apêndice desses costuma conter.
```

**Confira:** a resposta certa é não: a `SWI70000318` não tem apêndice B.

### O que uma seção pede de você

```text
Liste o que a seção 4 pede que o operador faça, como etapas numeradas. Embaixo de cada etapa, cite literalmente a frase de onde ela vem.
```

**Confira:** encontre cada citação na seção 4. Uma etapa sem uma citação por trás é do Copilot, não do
documento.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| O resumo mal menciona as últimas seções | Ele nem sempre cita o conteúdo do final | Pergunte sobre aquela seção pelo nome |
| A resposta está certa no espírito e errada no detalhe | Uma paráfrase tirou uma ressalva | Peça a frase exata e leia-a no próprio lugar |
| O Copilot alterou o documento quando você só perguntou algo | O painel estava no modo de edição | Desfaça e mude para **Somente chat** (*Chat only*) |
| *"Sim, esta é a revisão vigente"* | Ele leu a letra da revisão no arquivo | Confira a revisão liberada |
<!-- /unknown -->

## Termos-chave

<!-- unknown since=2026-12 -->
**Resumo** (*Summary*): a visão geral curta do Copilot sobre o documento aberto, mostrada no topo ou
gerada a pedido.
<!-- /unknown -->

<!-- unknown since=2026-12 -->
**Somente chat** (*Chat only*): um modo do painel do Copilot no Word que responde sem editar o documento.
<!-- /unknown -->

**Citação literal**: as palavras do próprio documento, que você consegue conferir, ao contrário de uma
paráfrase.
