---
title: Como o Copilot funciona
intro: As três ideias que explicam tudo o que o Copilot faz bem e tudo o que ele erra.
source: 37c83c3d
---
## Para que serve este módulo

O Copilot é realmente útil e, às vezes, erra com toda a confiança. As duas coisas vêm do mesmo
mecanismo, e três ideias explicam quase tudo: o que a peça dentro do Copilot de fato faz, a partir do
que ela trabalha quando responde e por que, às vezes, escreve algo que nunca foi verdade.

Você não precisa de nenhuma formação técnica para nada disso. O que você deve levar daqui é a
capacidade de ler uma resposta do Copilot e ter uma opinião sensata sobre se pode confiar nela.

## Antes de começar

Nada. O curso começa aqui. Tudo o que vem depois (prompts, o Copilot nos aplicativos do Office, agentes
que seus colegas publicaram) pressupõe este módulo e nada mais.

Reserve cerca de meia hora.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- explicar a um colega que nunca usou o Copilot o que ele está fazendo quando responde;
- dizer por que a mesma pergunta pode voltar com duas respostas diferentes;
- descrever a partir do que o Copilot está trabalhando em qualquer ponto de uma conversa, e o que
  acontece com isso quando a conversa fica longa;
- reconhecer um detalhe inventado numa resposta sobre o seu próprio trabalho e dar nome ao mecanismo
  por trás dele;
- decidir quando uma resposta precisa ser conferida no documento de origem, e conferi-la rapidamente.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído.
Veja o [cenário](../scenario/index.html) para conhecer a empresa, seus documentos e como ela trabalha.

Aqui você vai conhecer um documento, a instrução de trabalho `SWI70000318`, e uma resposta errada sobre
ele: um limite tirado da tabela errada, um apêndice que o documento não tem e a afirmação de ser a
revisão vigente, que nada sustenta. O resto do módulo explica como frases fluentes, confiantes e erradas
como essas chegam a ser escritas, e o que você faz a respeito.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. Você pergunta ao Copilot sobre a instrução de trabalho da inspeção da preparação de solda, e ele responde com confiança algo errado. Quais são as três causas possíveis, na ordem em que você deve conferi-las?</summary>

Primeiro, **ele nunca viu o documento**: o documento não foi anexado, ou está num lugar que o Copilot
não consegue acessar por você, e o modelo preencheu a lacuna com algo plausível. Segundo, **ele viu o
documento errado**: uma cópia antiga, uma revisão substituída ou outro documento com nome parecido.
Terceiro, e menos provável, **ele viu o documento certo e o leu errado**, geralmente porque você pediu um
resumo quando precisava de uma citação literal. Concluir que "o Copilot é ruim nisso" antes de conferir
as duas primeiras causas é o motivo mais comum para as pessoas desistirem dele cedo demais, e abrir a
citação resolve as duas em segundos.
</details>

<details>
<summary>2. O Copilot dá boas respostas sobre revestimento, mas de vez em quando inventa um número de documento. O que resolve: um modelo melhor, reformular a pergunta ou apontá-lo para os documentos reais?</summary>

Apontá-lo para os documentos reais. Um modelo melhor inventa com menos frequência, mas ainda inventa.
Reformular a pergunta geralmente deixa a resposta mais arrumada sem dar a ele nada novo com que
trabalhar, e uma resposta errada mais arrumada é pior, porque convence mais. Só colocar os documentos
reais à frente dele, e depois ler o que ele cita, muda o mecanismo que produziu o número inventado. Todo
o resto é ajustar algo que nunca foi a causa.
</details>
