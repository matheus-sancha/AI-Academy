---
title: Dividindo tarefas
source: c4de9730
---
## TL;DR

Um pedido longo que pede várias coisas de uma vez recebe uma resposta com os erros escondidos dentro dela.
Divida o trabalho em etapas ordenadas (extrair os fatos, depois organizá-los, depois escrever) e peça uma
etapa de cada vez. Confira cada resultado antes de construir em cima dele. Cada etapa é pequena o bastante
para ser conferida, e um erro flagrado na etapa um nunca chega ao e-mail da etapa quatro.

## Por que isso importa

Um prompt longo parece eficiente. A resposta volta inteira, fluente do começo ao fim, e você não consegue
ver em que cada parte se apoia. Se a mensagem para o planejador traz uma data, ela veio da QN, ou foi
preenchida porque mensagens assim costumam ter uma?

As orientações de prompts da Microsoft dizem que os modelos costumam se sair melhor quando uma tarefa é
dividida em etapas menores, e que a diferença cresce com o tamanho do material. Dividir também torna o
resultado conferível.

## Como funciona

A maioria dos trabalhos com documentos tem a mesma ordem por baixo:

```mermaid
flowchart LR
  A["1. Extrair<br/>os fatos, com citações"] --> B["2. Conferir<br/>contra a fonte"]
  B --> C["3. Organizar<br/>ordenar, comparar, decidir"]
  C --> D["4. Escrever<br/>o que você precisa"]
```

**Extraia primeiro.** Peça os fatos como uma lista simples, cada um com a frase de onde saiu. É nesta etapa
que a invenção é mais fácil de flagrar, porque um fato sem frase correspondente salta aos olhos.

**Confira antes de seguir.** Leia a lista contra a fonte. Corrija-a no chat (*"o item 3 não está na QN,
remova-o"*) antes que algo seja construído em cima dela.

**Depois organize.** Agrupe, compare ou destaque o que importa, trabalhando a partir da lista conferida, e
não do documento original.

**Escreva por último.** A essa altura os fatos já estão resolvidos; esta etapa só os redige.

Isso funciona numa única conversa, porque o resultado de cada etapa continua à frente do modelo para a
próxima ({{topic:context}}). Mantenha a conversa neste único trabalho. Quando passar para algo sem relação,
comece um chat novo.

## Na prática na In Company

Você precisa de duas coisas sobre a notificação de qualidade `300001234`: um resumo para a reunião da manhã
e uma mensagem curta para o planejador cuja programação é afetada pela unidade retida.

**Tudo de uma vez:**

> Leia esta QN, descubra o que ainda está em aberto, resuma-a para os líderes de equipe e redija uma
> mensagem no Teams para o planejador.

A mensagem diz que a unidade *"deve ser liberada até quinta-feira, assim que a disposição for concluída"*. A
QN não dá data nenhuma. Quinta-feira é uma continuação plausível, escrita porque mensagens assim costumam
trazer uma, e nada na resposta mostra de onde ela veio.

**Em etapas, num mesmo chat:**

1. *"Liste cada fato que o texto da QN abaixo afirma, um por linha, cada um seguido da frase de onde saiu.
   Não liste nada que não esteja no texto."* Você lê oito linhas contra a QN. As oito estão lá, e nenhuma
   traz uma data.
2. *"Só a partir dessa lista: quais itens ainda estão em aberto, e a QN diz quem é o responsável por cada
   um?"* Dois itens: a disposição, sob responsabilidade do engenheiro de qualidade, e a liberação da
   unidade, sem responsável informado.
3. *"Escreva o resumo da reunião a partir da lista conferida, com os títulos Encontrado, Onde, Feito até
   agora, Ainda em aberto, Não informado."* ({{topic:output}})
4. *"Redija uma mensagem de três linhas no Teams para o planejador: a unidade está retida na operação de
   revestimento, a disposição está pendente e ainda não há data de liberação definida."*

A mensagem da etapa 4 agora *diz* que não há data, a única coisa que o planejador mais precisava ouvir. A
conferência na etapa 1 é o que tornou o resto seguro.

> [!NOTE]
> Pedir ao Copilot que *mostre o raciocínio* numa única resposta longa não é a mesma coisa. Você continua
> com um único bloco para auditar. Pedidos separados dão resultados separados, cada um conferido antes do
> próximo.

## Como usar bem

- **Extraia com citações primeiro** para tudo com base em que você vai agir.
- **Uma etapa por mensagem.** Leia cada resposta antes de enviar a próxima.
- **Corrija no lugar.** Corrija uma etapa errada no chat antes de construir em cima dela.
- **Diga às etapas seguintes a partir do que trabalhar**: *"só a partir dessa lista"*.
- **Mantenha o chat num único trabalho**, e comece do zero para o próximo.
- **Guarde as etapas** que funcionaram como uma sequência que você pode reutilizar ({{topic:iterate}}).

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Um detalhe específico no rascunho final que nenhuma fonte contém | Tudo foi pedido de uma vez, e as lacunas foram preenchidas | Extraia os fatos com citações primeiro; construa só sobre a lista conferida |
| Uma etapa posterior contradiz uma anterior | Ele voltou ao documento, e não à sua lista conferida | Diga *"só a partir dessa lista"* |
| Dividir piorou as coisas no fim do chat | O chat se estendeu, ou estava em outra tarefa | Comece um chat novo para o trabalho e rode as etapas nele |
| As etapas parecem lentas para um trabalho pequeno | Nem todo trabalho precisa delas | Divida quando a resposta for usada para agir, ou quando a fonte for longa |

## Termos-chave

**Decomposição** (*decomposition*): dividir uma tarefa em etapas ordenadas, cada uma pedida e conferida
separadamente.

**Etapa de extração**: a primeira etapa, que lista os fatos da fonte com a frase de onde cada um saiu.
