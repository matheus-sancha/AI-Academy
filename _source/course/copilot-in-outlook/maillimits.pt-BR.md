---
title: Onde o Copilot no Outlook deixa a desejar
source: bbf90c24
---
## TL;DR

O e-mail tem duas armadilhas. Um resumo achata a conversa, então uma ressalva levantada uma vez e nunca
respondida pode sumir. E uma resposta redigida com fluência é enviada sem ser lida, com um compromisso
errado e o seu nome nela. O alcance do Copilot também termina na sua própria caixa de correio: caixas
compartilhadas, de arquivo morto e de grupo, e alguns e-mails criptografados, ficam fora da vista dele.

## Por que isso importa

A Microsoft diz isso diretamente: *"Revise, edite e verifique tudo o que ele criar para você."* A página de
privacidade dela acrescenta que as respostas geradas *"não têm garantia de serem 100% factuais"*. No
e-mail, essa revisão é a última etapa antes de algo chegar a outra pessoa.

## Como funciona

### Um resumo mantém o que foi repetido

Um resumo escolhe os pontos principais de uma conversa ({{topic:mailask}}). O que faz um ponto parecer
principal é as pessoas voltarem a ele. Um alerta levantado uma vez, na mensagem 4, e nunca respondido,
parece ruído. Mesmo assim, ele pode ser o que mais importa. Você não tem como pedir ao Copilot que
encontre o que ele não achou importante. Antes de uma resposta que comprometa alguém com qualquer coisa,
passe os olhos pela conversa em busca de condições, alertas e perguntas sem resposta.

### Um rascunho parece pronto

Um rascunho gerado não tem arestas que façam você parar e lê-lo. A correção é o hábito de
{{topic:mailmake}}: escreva você mesmo os fatos e leia toda mensagem por inteiro antes de enviá-la.

### O que o Copilot não alcança

<!-- verified tenant=2026-10 -->
As perguntas frequentes da Microsoft: os recursos do Copilot *"estão disponíveis apenas na caixa de correio
principal do usuário. Eles não estão disponíveis na caixa de correio de arquivo morto do usuário, em
caixas de correio de grupo, nem em caixas de correio compartilhadas e delegadas."* O Copilot também não
consegue ler e-mails criptografados com **S/MIME** ou com a **Criptografia de Chave Dupla** (*Double Key
Encryption*). O painel de chat precisa de uma conta de trabalho e do novo Outlook para Windows ou do
Outlook na web.
<!-- /verified -->

Para outros e-mails protegidos, o Copilot respeita os direitos que você tem. Ele só vê o que você já
poderia abrir ({{topic:visibility}}). A Microsoft também diz que os prompts, as respostas e os dados que o
Copilot lê *"não são usados para treinar LLMs de base"*.

### Limites menores

- **Idioma.** Muitos idiomas têm suporte. A priorização de e-mails tem suporte para menos idiomas (os
  idiomas de *Tier 1* da Microsoft).
- **Preparação de reuniões.** Quando pouca coisa foi compartilhada sobre uma reunião, a Microsoft diz que o
  resultado pode sair genérico.

<!-- verified tenant=2026-10 -->
A Microsoft não diz até que ponto o Copilot volta numa conversa antiga da sua caixa de correio principal,
nem se ele lê tipos de anexo além de PDF, Word e PowerPoint.
<!-- /verified -->

## Na prática na In Company

O controlador de documentos encerra os três documentos vencidos.

**A ressalva que sumiu.** O responsável pela folha de dados confirmou a retirada da `TDS70000044`
({{topic:mailtriage}}). Antes de enviar a resposta que a torna obsoleta, o controlador passa os olhos pela
conversa em busca de condições e encontra a mensagem 4, do setor de compras: *"A TDS70000044 é citada na
especificação de compra do nosso fornecedor de revestimento. Por favor, nos avisem antes de ela ser
retirada."* Ninguém respondeu, e nem o resumo nem a resposta a incluíram. O controlador acrescenta o setor
de compras à resposta e pede que atualizem a especificação primeiro. Enviada como foi redigida, a resposta
teria deixado o fornecedor citando uma folha de dados retirada.

**A caixa de correio que o Copilot não vê.** As perguntas dos responsáveis sobre as revisões também chegam
à caixa de correio compartilhada *Document Control* da In Company. Lá não há botão de resumo: o Copilot só
funciona na caixa de correio principal. A conversa é curta, então o controlador a lê.

**A resposta, lida uma vez.** O controlador lê a mensagem final de cima a baixo, confere os três números de
documento na conversa e a envia.

## Como usar bem

- **Passe os olhos pela conversa em busca de alertas e perguntas sem resposta** antes de qualquer resposta
  que comprometa alguém.
- **Leia todo rascunho por inteiro** antes de enviá-lo.
- **Saiba onde o Copilot não pode ajudar**: caixas de correio compartilhadas, delegadas, de grupo e de
  arquivo morto, e e-mails criptografados com S/MIME ou com Chave Dupla.
- **Espere resultados mais fracos** nos idiomas que a Microsoft suporta menos bem.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Antes e depois: a ressalva perdida.** *Ponto de partida:* a resposta *"Confirmado, retirar"* do responsável,
com **Ajude-me a responder** (*Help me reply*).
<!-- /unknown -->

```text
Responda confirmando que a TDS70000044 será retirada.
```

*Resultado:* uma resposta arrumada que nunca menciona o setor de compras. *Melhorado:*

```text
Responda confirmando que a TDS70000044 será retirada assim que o setor de compras tiver atualizado a
especificação de compra do fornecedor de revestimento. Peça ao setor de compras que confirme quando isso
estiver feito.
```

*Confira:* acrescente você mesmo o setor de compras aos destinatários, e leia a resposta inteira.

**Uma caixa de correio compartilhada.** *Ponto de partida:* uma conversa da caixa de correio *Document Control*,
colada no Copilot Chat ({{topic:m365chat}}).

```text
Abaixo está uma conversa de e-mail. Liste cada pergunta que um responsável faz, com a mensagem em que ela
está. Não as responda.
```

*Confira:* passe os olhos pela conversa e conte você mesmo as perguntas.

**A última leitura.** *Ponto de partida:* a sua mensagem final, colada no Copilot Chat.

```text
Liste todas as datas, compromissos, nomes e números de documento da mensagem abaixo, um por linha.
```

*Confira:* cada linha na conversa, depois leia a mensagem mais uma vez.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Falta um alerta do início da conversa | Levantado uma vez e sem resposta, então não é um ponto principal | Procure condições e perguntas antes de responder |
| Um compromisso errado foi enviado | Um rascunho fluente foi enviado sem ser lido | Leia toda mensagem por inteiro antes de enviar |
| Nada de Copilot numa caixa de correio compartilhada | O Copilot só funciona na sua caixa de correio principal | Leia você mesmo |
| *"Não é possível resumir"* (*"Can't summarise"*) numa mensagem criptografada | S/MIME e a Criptografia de Chave Dupla ficam fora do alcance dele | Leia você mesmo a mensagem |
| Um resumo genérico para preparar uma reunião | Pouca coisa foi compartilhada sobre a reunião | Acrescente você mesmo os documentos, ou prepare-se sem o Copilot |
<!-- /unknown -->

## Termos-chave

**Caixa de correio principal** (*primary mailbox*): a sua própria caixa de correio, a que o Outlook abre
com a sua conta. As caixas compartilhadas, delegadas, de grupo e de arquivo morto são separadas.

**Caixa de correio compartilhada** (*shared mailbox*): uma caixa de correio que várias pessoas leem e da
qual enviam, como o endereço de uma equipe.

**S/MIME, Criptografia de Chave Dupla** (*Double Key Encryption*): duas formas de criptografar e-mails de
modo que o Copilot não consiga lê-los.
