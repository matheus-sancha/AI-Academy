---
title: Redigindo uma resposta e recebendo orientação
source: f63e6e35
---
## TL;DR

O Copilot no Outlook pode redigir uma mensagem a partir de poucas palavras e orientar uma mensagem que você
escreveu, sobre o tom, a clareza e como o leitor provavelmente vai recebê-la. A orientação é o hábito mais
seguro: os seus fatos e compromissos continuam sendo seus, e só muda o jeito como eles chegam ao leitor.
Seja qual for a opção, leia a mensagem inteira antes de enviá-la.

## Por que isso importa

Um e-mail redigido pelo Copilot é fluente e educado, e é por isso que ele é enviado sem ser lido. Depois de
enviado, qualquer data ou promessa nele é sua. Os fatos devem vir de você, não do que um modelo acha
provável ({{topic:llm}}).

## Como funciona

### Redigindo

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Comece uma mensagem nova, selecione o ícone do **Copilot** na barra de ferramentas e depois **Rascunho**
(*Draft*) (no Outlook clássico, **Rascunho com o Copilot**, *Draft with Copilot*). Digite o que você quer
e selecione **Gerar** (*Generate*). Você pode mudar o tamanho ou o tom, tentar de novo ou dar um novo
prompt. Quando estiver satisfeito, selecione **Manter** (*Keep it*), depois edite e envie. Responder
funciona do mesmo jeito, a partir de **Ajude-me a escrever** (*Help me write*) ou **Ajude-me a
responder** (*Help me reply*). A redação não funciona em mensagens escritas em texto sem formatação, só em
HTML. O caminho foi conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

A Microsoft observa que, quando você mantém um rascunho, o rótulo de confidencialidade da mensagem pode
subir se o conteúdo gerado tiver um rótulo mais alto. Confira o rótulo antes de enviar.

### Orientação

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Escreva a mensagem você mesmo, selecione o ícone do **Copilot** e depois **Orientação do Copilot**
(*Coaching by Copilot*). O Copilot comenta o **tom** (*tone*), a **clareza** (*clarity*) e o
**sentimento do leitor** (*reader sentiment*). Você pode incorporar as sugestões à mão ou selecionar
**Aplicar todas as sugestões** (*Apply all suggestions*). O caminho foi conferido na interface em
inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

<!-- unknown since=2026-12 -->
**Aplicar todas as sugestões** (*Apply all suggestions*) gera o seu texto de novo, com o risco de
qualquer reescrita: uma data suavizada, uma condição descartada.
<!-- /unknown -->

### Qual usar

<!-- unknown since=2026-12 -->
| Você começa de | O que preenche a mensagem | Falha típica |
|---|---|---|
| Poucas palavras para o Copilot | A ideia que o Copilot faz do que uma mensagem assim diz | Detalhes inventados: datas, ofertas, promessas |
| O seu próprio rascunho, com orientação | Os seus fatos, e as sugestões do Copilot sobre como eles chegam ao leitor | Uma ressalva perdida se você usar *Aplicar todas* (*Apply all*) sem ler |
| O seu próprio rascunho, enviado como escrito | Os seus fatos e o seu tom | Só o que você arriscaria sem o Copilot |
<!-- /unknown -->

Como no Word ({{topic:wordmake}}), quanto mais do conteúdo for seu, menos o Copilot consegue inventar.

## Na prática na In Company

Com a conversa resumida ({{topic:mailask}}), o controlador de documentos da In Company escreve aos três
responsáveis.

**O rascunho rápido.** *"Lembre os responsáveis pelo SOP70000114, pela SWI70000318 e pela TDS70000044 de
que a revisão deles está atrasada."* O rascunho é cortês. Ele também pede aos três responsáveis que
*"concluam a revisão até o fim do mês"*. Isso já estava desatualizado: a folha de dados está proposta para
retirada, não para revisão. E ele termina assim: *"Se precisarem de mais tempo, é possível combinar uma
prorrogação de 30 dias."* Ninguém ofereceu isso, e o controlador não pode concedê-la. Descarte o rascunho.

**Os seus fatos, com orientação.** O controlador escreve três parágrafos curtos, um por documento:

- `SOP70000114`: confirme, por favor, se ele precisa de uma revisão completa ou só de uma nova data de
  revisão, até sexta-feira.
- `SWI70000318`: nenhuma ação até que a revisão C seja liberada sob a `ECN70000042`; a revisão estará
  então concluída.
- `TDS70000044`: confirme, por favor, a retirada que você propôs, para que ela possa ser declarada obsoleta.

<!-- unknown since=2026-12 -->
**Orientação do Copilot** (*Coaching by Copilot*) diz que a abertura soa ríspida e sugere explicar por
que as datas importam. Faz sentido: o controlador incorpora isso à mão.

**Aplicar tudo, ler uma vez.** Testando **Aplicar todas as sugestões** (*Apply all suggestions*) numa
cópia, o controlador descobre que *"até sexta-feira"* virou *"assim que possível"*. É mais suave, e
significa que ninguém precisa responder. O controlador fica com a versão editada à mão.
<!-- /unknown -->

## Como usar bem

- **Escreva você mesmo os fatos**: números de documento, datas, pedidos.
- **Use a orientação para o jeito como a mensagem chega ao leitor**, não para o que ela diz.

<!-- unknown since=2026-12 -->
- **Leia o que *Aplicar todas as sugestões* (*Apply all suggestions*) mudou**: datas, nomes, condições.
<!-- /unknown -->

- **Nunca envie um compromisso que você não escreveu**: uma prorrogação, uma aprovação, uma data.
- **Leia a mensagem inteira antes de enviá-la**, e confira o rótulo de confidencialidade dela.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Antes e depois: um lembrete.** *Ponto de partida:* uma mensagem nova, com **Rascunho** (*Draft*).
<!-- /unknown -->

```text
Lembre os responsáveis de que as revisões deles estão atrasadas.
```

*Resultado:* um lembrete educado, com um prazo errado e uma prorrogação que ninguém ofereceu.
*Melhorado:*

```text
Um parágrafo curto por documento. SOP70000114: peça ao responsável que confirme até sexta-feira se ele
precisa de uma revisão completa ou só de uma nova data de revisão. SWI70000318: nenhuma ação até que a
revisão C seja liberada sob a ECN70000042. TDS70000044: peça ao responsável que confirme a retirada que
propôs. Não ofereça mais nada.
```

*Confira:* cada data e cada pedido como você os escreveu, e nada acrescentado.

<!-- unknown since=2026-12 -->
**Uma resposta.** *Ponto de partida:* a mensagem 4 da conversa, do setor de compras, com **Ajude-me a
responder** (*Help me reply*).
<!-- /unknown -->

```text
Agradeça ao setor de compras pelo aviso sobre a TDS70000044. Diga que vamos avisá-los antes de ela ser
retirada e pergunte quem atualiza a especificação de compra do fornecedor de revestimento. Não prometa nenhuma data.
```

*Confira:* nenhuma data ou promessa que você não escreveu.

<!-- unknown since=2026-12 -->
**Mude o tom, mantenha os fatos.** *Ponto de partida:* um rascunho que você gerou, antes de **Manter**
(*Keep it*).
<!-- /unknown -->

```text
Deixe isto mais caloroso, mas mantenha todas as datas, números de documento e pedidos exatamente como
estão escritos.
```

*Confira:* compare com a versão anterior; *"até sexta-feira"* tem de sobreviver.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| O rascunho oferece algo que você não pode dar | Nada lhe informou os fatos, então ele escreveu o que é provável | Descarte; escreva você mesmo os fatos, depois peça orientação |
| *"Até sexta-feira"* virou *"assim que possível"* | *Aplicar todas as sugestões* (*Apply all suggestions*) gerou o texto de novo | Incorpore as sugestões à mão, ou restaure a data |
| **Rascunho** (*Draft*) não aparece | A mensagem está em texto sem formatação | Mude a mensagem para HTML |
| O rótulo de confidencialidade mudou | O conteúdo gerado pode elevá-lo | Confira o rótulo antes de enviar |
<!-- /unknown -->

## Termos-chave

<!-- unknown since=2026-12 -->
**Rascunho com o Copilot** (*Draft with Copilot*): o Copilot escreve uma mensagem a partir do seu prompt,
e você a mantém, ajusta ou descarta.

**Orientação do Copilot** (*Coaching by Copilot*): o Copilot comenta uma mensagem que você escreveu,
sobre o tom, a clareza e o sentimento do leitor.
<!-- /unknown -->

**Rótulo de confidencialidade** (*sensitivity label*): uma marcação numa mensagem ou num arquivo que diz o
quanto o conteúdo é confidencial.
