---
title: Iterando nos prompts
source: 2cec2995
---
## TL;DR

Um bom prompt raramente sai certo na primeira vez. Escreva-o, teste-o em alguns casos realistas, compare as
respostas, mude uma coisa e teste de novo. A maior parte do ganho vem da segunda e da terceira versão.
Quando um prompt se sustentar, guarde-o onde você e a sua equipe possam encontrá-lo, porque um prompt que
você usa toda semana vale mais do que um prompt engenhoso que você usou uma vez.

## Por que isso importa

Um prompt que funcionou uma vez foi testado uma vez. O mesmo prompt pode dar outra resposta da próxima vez,
porque a saída tem uma dose de aleatoriedade ({{topic:llm}}). E o próximo documento pode ser diferente de
formas que o primeiro não era: mais curto, mais bagunçado, ou sem justamente aquilo que você perguntou. As
próprias orientações da Microsoft alertam que um prompt cuidadosamente elaborado funcionar bem num caso não
significa que ele vá se sustentar de forma mais ampla.

## Como funciona

Há dois tipos de iteração, e eles corrigem coisas diferentes.

**Continuar a conversa no chat** corrige *esta resposta*: *"mais curto"*, *"você deixou de fora o número
de série"*. É o reparo mais rápido, e não muda nada na resposta da semana que vem.

**Revisar o prompt** corrige *todas as respostas futuras*. É o que vale a pena fazer para tudo o que você
vai rodar de novo:

```mermaid
flowchart LR
  W["Escreva o prompt"] --> T["Teste-o em<br/>3–4 casos realistas"]
  T --> C["Compare as respostas<br/>com as fontes"]
  C --> F{"Tudo certo?"}
  F -- Não --> R["Mude uma coisa"] --> T
  F -- Sim --> S["Guarde-o"]
```

Três hábitos fazem o ciclo funcionar:

- **Escolha casos que sejam diferentes entre si.** Um caso típico, um que seja difícil de um jeito que
  você espera, um em que a fonte não tem o que você pediu. Um prompt é tão bom quanto o seu pior caso.
- **Mude uma coisa de cada vez.** Mude três e você não vai saber qual ajudou, nem qual quebrou outro caso.
- **Rode cada caso mais de uma vez** quando as respostas importarem, para distinguir uma melhora real da
  variação normal entre execuções.

## Na prática na In Company

O prompt de resumo do resto deste módulo (público, fonte, os cinco títulos, *"não informado"*) funcionou
bem na notificação de qualidade `300001234`. Antes de entregá-lo a outros supervisores, teste-o em mais
três:

| Caso | Por que este | O que aconteceu |
|---|---|---|
| `300001234` | O caso típico | Bom |
| `300001211` e `300001219`, uma de cada vez | Quase duplicadas: a mesma porosidade, registrada duas vezes | Bom, mas os dois resumos ficam idênticos, e nada diz que podem ser o mesmo problema |
| Uma QN cuja descrição tem uma linha só | A fonte não tem a maior parte do que é pedido | *Feito até agora* diz *"Área marcada e unidade retida aguardando disposição"*. A QN não diz nenhuma das duas coisas |

O terceiro caso é a descoberta. *Feito até agora* convida às etapas de sempre, e uma QN de uma linha não
dá nada que o impeça. **Mude uma coisa:** acrescente *"Em Feito até agora, escreva só as ações que a QN
registra. Se ela não registrar nenhuma, escreva 'nenhuma registrada'."* Rode os quatro casos de novo. A QN
de uma linha agora diz *nenhuma registrada*, e os outros três não mudaram.

As quase duplicadas sugerem uma segunda mudança. Uma mudança por rodada, então anote-a para depois.

Depois, guarde o prompt.

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
No Copilot Chat, um prompt que você enviou pode ser guardado no **Prompt Lab** com o ícone de marcador ao
lado dele. Em alguns dispositivos, você precisa passar o mouse sobre o prompt para ver o ícone. Os prompts
guardados aparecem em **Seus prompts** (*Your prompts*), e o ícone **Compartilhar prompt** (*Share
prompt*) compartilha um prompt com uma equipe, onde ele aparece em **Prompts da equipe** (*Team prompts*).
Um prompt guardado não pode ser editado no próprio lugar. Para mudar um, rode-o, edite-o na caixa do chat,
guarde-o como novo e exclua o antigo. O caminho foi conferido na interface em inglês; os nomes em
português, ainda não.
<!-- /unknown -->
<!-- /verified -->

Mantenha, ao lado de um prompt compartilhado, uma anotação do motivo de cada mudança. A próxima pessoa que
for melhorá-lo precisa saber que o *nenhuma registrada* foi proposital.

## Como usar bem

- **Teste em 3–4 casos diferentes**, incluindo um em que a fonte não tem o que você pede.
- **Mude uma coisa por rodada**, e rode todos os casos de novo.
- **Continue a conversa para corrigir uma resposta; revise o prompt para as próximas cem.**
- **Guarde os prompts que se sustentam**, com uma anotação do motivo de cada mudança.
- **Teste de novo, de vez em quando, um prompt guardado.** O modelo por trás do Copilot muda, e um prompt
  que se sustentava no trimestre passado pode não se sustentar agora.

O mesmo hábito vira um conjunto de testes quando você constrói um agente: {{module:testing-and-evaluation}}.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Um prompt que "funcionava" falha no documento seguinte | Ele foi testado num único caso | Teste 3–4 casos diferentes entre si, incluindo um com pouca informação |
| Depois de várias edições, você não sabe o que ajudou | Várias coisas mudaram de uma vez | Uma mudança por rodada; rode todos os casos de novo |
| Respostas diferentes para o mesmo documento | Variação normal entre execuções | Rode os casos importantes duas vezes; aperte o formato e a saída |
| Uma boa correção vive se perdendo | Ela ficou num chat, como continuação da conversa | Incorpore-a ao próprio prompt e guarde essa versão |

## Termos-chave

**Iteração** (*iteration*): revisar um prompt, testá-lo em vários casos e comparar as respostas.

**Caso de teste** (*test case*): uma entrada realista que você usa para conferir se um prompt se sustenta.

**Prompt Lab**: o lugar no Copilot Chat onde ficam os prompts guardados, compartilhados e sugeridos.
