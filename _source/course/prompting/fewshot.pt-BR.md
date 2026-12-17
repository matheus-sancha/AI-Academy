---
title: Exemplos few-shot
source: e9b56829
---
## TL;DR

Mostrar ao Copilot um exemplo da resposta que você quer costuma funcionar melhor do que descrevê-la. Um
exemplo é *one-shot*, vários são *few-shot*, nenhum é *zero-shot*. O modelo absorve do exemplo o tamanho, o
layout, o tom e o nível de detalhe de um jeito que um parágrafo de descrição raramente transmite. Ele também
absorve coisas que você não queria que ele copiasse, então mantenha os exemplos curtos, realistas e
claramente identificados.

## Por que isso importa

Algumas coisas são difíceis de descrever e fáceis de mostrar. *"Curto, simples, sem códigos, títulos nesta
ordem"* ainda deixa uma dúzia de escolhas em aberto: curto quanto, quais títulos, frases completas ou
fragmentos. Um único resumo pronto resolve todas de uma vez.

Os exemplos também mantêm um formato estável. Líderes de equipe que recebem um resumo de QN toda manhã
querem que cada um venha organizado do mesmo jeito.

## Como funciona

O modelo continua o texto à frente dele da forma mais provável ({{topic:llm}}). Coloque nesse texto uma
entrada e uma saída prontas, e a continuação mais provável é *outra parecida*. As orientações da Microsoft
destacam que isso não é aprendizado no sentido duradouro. O modelo não muda. O exemplo molda esta resposta e
desaparece quando o chat termina.

As orientações da Microsoft mostram isso com uma tarefa de classificação: sem exemplos, o modelo chuta; com
três, ele segue o padrão à risca, até para um rótulo que nenhum exemplo usou.

Isso tem dois lados. O modelo copia tudo o que parece fazer parte do padrão:

- **Tamanho e layout**, que costumam ser o que você queria.
- **Redação e detalhes específicos**, que costumam não ser. Um número de série ou uma expressão do exemplo
  pode aparecer na nova resposta.
- **Ordem.** Os modelos dão peso extra ao que vem por último, então, com vários exemplos, o último é o que
  mais influencia.

Por isso as regras de um bom exemplo são poucas e rígidas: **curto, realista, coerente com a saída que você
quer e claramente identificado como exemplo.** Mantenha os exemplos juntos, em vez de espalhados entre as
suas instruções.

## Na prática na In Company

Certa vez você escreveu à mão um resumo da notificação de qualidade `300001211`, e todo mundo gostou. Mostre
esse formato em vez de descrevê-lo:

> Resuma a nova notificação de qualidade para os líderes de equipe exatamente no mesmo layout do exemplo.
> O exemplo é sobre uma QN **diferente**. Use só o layout dele, nunca os fatos.
>
> **Exemplo (QN 300001211):**
> **Encontrado:** porosidade no revestimento do furo de um corpo de válvula
> **Onde:** unidade de árvore de natal molhada, na etapa de revestimento
> **Feito até agora:** área marcada, unidade retida
> **Ainda em aberto:** se será reparada ou sucateada; nenhuma decisão registrada
> **Não informado:** causa
>
> **Nova QN:**
> \---
> *(texto da QN 300001234)*
> \---

A resposta chega com os mesmos cinco títulos, no mesmo tamanho e com o mesmo grau de simplicidade. Leia-a
contra a QN mesmo assim. Numa das execuções, a linha *Onde* diz *"unidade de árvore de natal molhada, na
etapa de revestimento"*, palavra por palavra do exemplo, quando a nova QN dá o nome da unidade dela,
`XT-V2-1042`. O exemplo não tinha número de série, então a resposta também não teve.

Há duas correções. Ou faça o exemplo trazer o detalhe que você quer, dando a ele um número de série próprio
para que a resposta faça o mesmo, ou diga isso com palavras: *"sempre informe o número de série."* Descrever
e mostrar funcionam juntos. Use o exemplo para o formato e uma frase para qualquer regra que o exemplo não
deixe óbvia.

> [!IMPORTANT]
> Nunca cole uma resposta real antiga como exemplo sem lê-la antes. O que ela tiver errado, ela vai ensinar.

## Como usar bem

- **Mostre o formato quando descrevê-lo levaria mais de uma frase.** Títulos, o layout de uma tabela, um
  tom.
- **Use um bom exemplo antes de usar vários.** Acrescente um segundo só se o primeiro estiver sendo copiado
  ao pé da letra, e faça os dois terem conteúdos diferentes.
- **Identifique-o** como exemplo e diga o que aproveitar dele: layout, tamanho, tom.
- **Mantenha-o curto.** Um exemplo mais longo do que a resposta que você quer também ensina a ser *longo*.
- **Guarde os bons exemplos num lugar onde você vá encontrá-los.** Um resumo de que todos gostaram merece
  ser guardado como modelo para o próximo ({{topic:iterate}}).

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Um detalhe do exemplo aparece na nova resposta | O modelo copiou o conteúdo, além do padrão | Identifique o exemplo como outro caso; confira a resposta em busca de detalhes vazados |
| As respostas seguem o exemplo ao pé da letra | Um único exemplo, lido como modelo de redação | Acrescente um segundo exemplo com conteúdo diferente |
| Um detalhe de que você precisa sempre falta | O exemplo não o mostrava | Coloque-o no exemplo, ou declare-o como regra |
| O formato se desvia depois de algumas respostas | O exemplo ficou muito para trás num chat longo | Repita-o, ou comece um chat novo ({{topic:context}}) |

## Termos-chave

**Zero-shot**: um prompt sem exemplos, só com instruções.

**One-shot / few-shot**: um prompt com um, ou vários, exemplos da entrada e da resposta que você quer.

**Vazamento do exemplo** (*example leakage*): o conteúdo de um exemplo, e não só o padrão dele, aparecendo
na resposta.
