---
title: Redigindo mensagens e anotações
source: b576b7eb
---
## TL;DR

<!-- unknown since=2026-12 -->
No Teams, o Copilot reformula mensagens que você já escreveu. Selecione **Reescrever com o Copilot**
(*Rewrite with Copilot*) para ter outras versões ou um novo tamanho ou tom. Ele também pode traduzir. Os
fatos são seus antes de o Copilot começar, então é o hábito seguro do e-mail embutido na caixa de redação.
O que falta conferir é o que uma reescrita mudou: um ajuste de tom pode transformar uma esperança numa
promessa.
<!-- /unknown -->

## Por que isso importa

Uma publicação de canal chega a uma equipe inteira, e as pessoas agem com base nela. Uma nota caprichada que
diz algo que você não quis dizer é pior do que uma nota mal-ajambrada, porque ninguém a questiona.

## Como funciona

### Primeiro as suas palavras

A página da Microsoft é sobre reescrever: *"A caixa de redação agora inclui o Copilot para ajudar você a
reescrever e editar mensagens de chat e de canal, ajustando o tom e o tamanho."* Você escreve, o Copilot
reformula: a ordem que {{topic:mailmake}} recomenda para o e-mail.

Para um primeiro rascunho a partir do nada, dê os fatos ao Copilot Chat ({{topic:m365chat}}) e depois leia
o resultado como se um colega o tivesse escrito.

### Reescrever e Ajustar

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
1. Escreva a sua mensagem na caixa de redação.
2. Selecione **Reescrever com o Copilot** (*Rewrite with Copilot*) abaixo da caixa e depois escolha
   **Reescrever** (*Rewrite*) ou **Ajustar** (*Adjust*).
   - **Reescrever** oferece outras versões, e você passa de uma para outra com as setas.
   - **Ajustar**: **Deixar** (*Make it*) conciso ou mais longo; **Fazer soar** (*Make it sound*) casual,
     profissional, confiante ou entusiasmado.
3. Selecione **Substituir** (*Replace*) para usar a nova versão, ou **X** para manter a sua. Depois
   selecione **Enviar** (*Send*).

Para reformular uma mensagem que você já enviou, passe o mouse sobre ela, selecione **Editar** (*Edit*) e
depois **Reescrever com o Copilot**. Selecione **Concluído** (*Done*) para salvá-la. O caminho foi
conferido na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

Você também pode selecionar uma única frase desajeitada e reformular só ela.

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
As perguntas frequentes da Microsoft descrevem uma opção **Tom personalizado** (*Custom Tone*) em que você
pode *"refinar o tom, traduzir a mensagem ou acrescentar contexto adicional"*. O caminho foi conferido na
interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

### O que conferir

<!-- unknown since=2026-12 -->
O risco está nas palavras que têm peso: *deve ser* contra *será*, *por volta de* contra *até*, uma condição
contra uma afirmação. Leia a nova versão comparando-a com a sua antes de selecionar **Substituir** (*Replace*).
<!-- /unknown -->

## Na prática na In Company

A revisão C da `SWI70000318`, *Cladding Preparation and Inspection*, está quase pronta, e a `ECN70000042`
está aguardando por ela. Um engenheiro de qualidade digita uma nota rápida para o canal de engenharia de
manufatura:

> *rev C da SWI70000318 deve ser liberada semana q vem se inspetor de UT confirmado. seç 4 inclui
> inspeção UT antes do revestimento, seç 5 limite de porosidade mais rígido. furos XT já na fila continuam
> na rev B. ECN70000042*

Os fatos estão certos, mas a nota é difícil de ler.

<!-- unknown since=2026-12 -->
O engenheiro seleciona **Reescrever com o Copilot** (*Rewrite with Copilot*) > **Ajustar** (*Adjust*) >
**Fazer soar** (*Make it sound*) profissional:
<!-- /unknown -->

> *A revisão C da SWI70000318 tem liberação prevista para a próxima semana, sujeita à confirmação de um
> inspetor de ultrassom (UT). A seção 4 acrescenta uma inspeção por UT antes do revestimento, e a seção 5
> deixa mais rigoroso o limite de porosidade. Os furos XT que já estão na fila continuarão seguindo a
> revisão B. Esta mudança é acompanhada pela ECN70000042.*

<!-- unknown since=2026-12 -->
Todos os fatos sobreviveram. O engenheiro experimenta também **confiante** (*confident*):
<!-- /unknown -->

> *A revisão C da SWI70000318 será liberada na próxima semana. …*

A condição sumiu: *deve ser, se* virou *será*, para uma data que depende de um inspetor que ninguém
confirmou. O engenheiro publica a versão profissional, lida mais uma vez em comparação com a própria nota.

Um colega da planta pede o texto em português (o canal escreve em inglês). O engenheiro usa a opção
personalizada para traduzi-lo. Antes de enviar, confere se os dois números de documento e o número da ECN
passaram sem alteração.
<!-- verified tenant=2026-10 -->
As páginas da Microsoft não dizem se uma tradução mantém intactos os identificadores e os termos técnicos.
<!-- /verified -->

## Como usar bem

- **Escreva primeiro os fatos**, depois deixe o Copilot mudar o jeito como eles soam.
- **Compare a reescrita com a sua versão**: datas, condições, *deve ser* contra *será*.
- **Reformule só a frase desajeitada**, selecionando-a.
- **Mantenha a sua própria versão**, com o **X**, quando nenhuma sugestão for melhor.
- **Confira números e nomes** numa tradução antes de enviá-la.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**O tom sem perder uma condição.** *Ponto de partida:* a sua nota na caixa de redação, e a opção **Tom
personalizado** (*Custom Tone*).
<!-- /unknown -->

```text
Deixe o texto profissional. Mantenha "deve ser" e "se" exatamente como estão, e todos os números de
documento.
```

<!-- unknown since=2026-12 -->
*Confira:* a condição ainda é uma condição antes de você selecionar **Substituir** (*Replace*).
<!-- /unknown -->

**Uma tradução.** *Ponto de partida:* a mesma opção.

```text
Traduza para o português do Brasil. Mantenha SWI70000318, ECN70000042 e a sigla UT exatamente como estão
escritas.
```

*Confira:* cada número e cada sigla, caractere por caractere.

**Antes e depois: uma publicação a partir do nada.** *Ponto de partida:* o Copilot Chat ({{topic:m365chat}}).

```text
Escreva uma publicação do Teams dizendo que a revisão C da SWI70000318 está chegando.
```

*Resultado:* uma publicação animada, prometendo a liberação para a próxima semana e passando todos os
furos XT para a revisão C. *Melhorado:*

```text
Escreva uma publicação do Teams de no máximo quatro frases, usando só estes fatos: a revisão C da
SWI70000318 deve ser liberada na próxima semana se um inspetor de UT for confirmado; a seção 4 acrescenta
uma inspeção por UT antes do revestimento; a seção 5 deixa mais rigoroso o limite de porosidade; os furos
XT que já estão na fila continuam na revisão B; acompanhada pela ECN70000042.
```

*Confira:* cada fato na sua lista, e nada acrescentado.

## Armadilhas

<!-- unknown since=2026-12 -->
| Sintoma | Causa | Correção |
|---|---|---|
| Uma condição sumiu | Um ajuste de tom a reescreveu como afirmação | Compare com a sua versão antes de **Substituir** (*Replace*) |
| Uma versão mais curta perdeu um fato | **Conciso** (*Concise*) corta o que parece menos importante | Use numa seleção, ou corte à mão |
| Você não consegue tirar uma mensagem de uma caixa vazia | A caixa de redação reescreve o que você digitou | Digite os fatos primeiro, ou redija no Copilot Chat |
| Uma publicação enviada agora diz outra coisa | **Editar** (*Edit*) > **Reescrever com o Copilot** (*Rewrite with Copilot*) mudou mais do que você queria | Leia antes de **Concluído** (*Done*) |
<!-- /unknown -->

## Termos-chave

**Caixa de redação** (*compose box*): a caixa na parte de baixo de um chat ou canal, onde você digita uma
mensagem.

<!-- unknown since=2026-12 -->
**Reescrever** (*Rewrite*): uma opção do Copilot que sugere outras versões do que você escreveu.

**Ajustar** (*Adjust*): uma opção do Copilot que muda o tamanho ou o tom do que você escreveu.
<!-- /unknown -->
