---
title: Alucinações e fundamentação
source: 8267f30b
---
## TL;DR

Uma alucinação é uma resposta confiante, fluente e errada. Não é um defeito de funcionamento: o modelo
escreve o que é *provável*, e um número de documento com cara de plausível é provável. Reformular a
pergunta não resolve, e um modelo melhor só reduz o problema. A **fundamentação** (*grounding*) muda o
mecanismo: você coloca conteúdo confiável à frente do modelo e pede que ele responda só a partir dele,
com citações.

## Por que isso importa

Um assistente que acerta 95% das vezes e mostra que está em dúvida nos outros 5% é útil. Um que acerta
95% das vezes e está *igualmente confiante* nos outros 5% é perigoso, porque nada na resposta distingue
um caso do outro. Fluência não é sinal de exatidão. Na In Company, um critério de aceitação inventado
leva à aprovação de uma solda que deveria ter sido rejeitada, e "o Copilot disse" não serve de defesa.

## Como funciona

Três mecanismos diferentes produzem respostas erradas.

**1. Preencher uma lacuna.** Nada do que o modelo tem à frente cobre o que você perguntou. Se ele nunca
viu o `SOP70000101`, escreve a versão mais plausível: forma certa, vocabulário certo, conteúdo inventado.
A correção é a fundamentação.

**2. Misturar.** O modelo já viu muito sobre um assunto e combina tudo. Perguntado sobre os critérios de
aceitação de um revestimento por solda (*weld overlay*), ele produz algo que soa como uma norma do
setor, porque é uma média de muitas.

**3. Ler errado.** O documento certo estava lá e o modelo o usou mal: pegou a linha errada, ou resumiu
onde deveria ter citado literalmente. Mais documentos não resolvem isso; pedir que ele cite o trecho, e
depois conferir, resolve.

```mermaid
flowchart TB
  A[Resposta errada] --> B{O documento certo<br/>estava à frente dele?}
  B -- Não --> C["Lacuna ou mistura<br/>→ dê o documento a ele"]
  B -- Sim --> D{Ele citou literalmente<br/>ou parafraseou?}
  D -- Parafraseou --> E["→ peça que cite literalmente e indique a fonte"]
  D -- Citou --> F["Trecho ou valor errado<br/>→ confira a fonte você mesmo"]
```

A fundamentação funciona porque muda o que é provável: com o texto real à frente, o modelo tem muito
mais chance de reproduzi-lo do que de inventar. Não é garantia. As citações permitem conferir em
segundos, e a falta de uma já é, por si só, um alerta.

## Na prática na In Company

### Auditando uma resposta afirmação por afirmação

Com a instrução de trabalho `SWI70000318` anexada, você pergunta: *"O que este documento exige antes de
liberar uma superfície de vedação revestida?"* O Copilot responde:

> Inspecione a superfície revestida visualmente e com um ensaio por líquido penetrante (seção 5.2).
> Indicações de até **1,5 mm** são aceitáveis. Registre os resultados na folha de inspeção do
> **apêndice B**. Esta é a revisão vigente do procedimento.

Confira uma afirmação de cada vez, contra o documento:

| Afirmação | Veredicto | Mecanismo |
|---|---|---|
| Inspeção visual e por líquido penetrante, seção 5.2 | Sustentada | — |
| Até 1,5 mm | **Contradita**: 1,5 mm é a tabela das superfícies que não são de vedação; as superfícies de vedação admitem 0,8 mm | Ler errado: as duas tabelas estavam lá e ele pegou a primeira |
| Os resultados vão no apêndice B | **Sem sustentação**: o documento não tem apêndice B | Misturar: muitas instruções de trabalho têm um |
| Esta é a revisão vigente | **Sem sustentação**: o documento não tem como mostrar isso, e a capa mostra uma data de revisão já vencida | Preencher uma lacuna |

A afirmação misturada é a perigosa: o limite errado é flagrado por qualquer pessoa que confira a tabela,
mas o apêndice parece um detalhe útil, então é a afirmação que você tem menos chance de questionar.

A resposta que você queria:

> Para uma superfície de vedação, a seção 5.2 exige uma inspeção visual e um ensaio por líquido
> penetrante, com indicações de até **0,8 mm** (1,5 mm vale para superfícies que não são de vedação). A
> seção 5.2 não diz onde os resultados são registrados. A capa mostra uma data de revisão já vencida,
> então confirme com o responsável pelo documento se esta revisão ainda é a que deve ser usada.
> *Fonte: `SWI70000318`, seção 5.2 e capa.*

> [!IMPORTANT]
> A frase mais valiosa é o alerta que ninguém pediu. Alguns documentos da In Company estão com a data de
> revisão vencida; uma resposta que deixa isso passar dá uma resposta verdadeira à pergunta errada.

## Como usar bem

- **Dê a fonte a ele** para tudo o que é específico da In Company: números de documento, procedimentos,
  limites, datas.
- **Peça que ele responda só a partir dessa fonte**, e que diga quando a fonte não cobre a pergunta.
  "Não encontrei isso" é uma boa resposta.
- **Peça citações, e abra-as** para tudo aquilo com base em que você vai agir.
- **Desconfie mais do detalhe que você não pediu.**

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Uma resposta confiante sobre um documento que o Copilot nunca viu | Preencher uma lacuna | Dê o documento a ele |
| Critérios técnicos plausíveis, mas errados | Misturar conhecimento geral | Aponte-o para a norma da própria In Company; peça citações |
| Documento certo, valor errado | Ler errado, muitas vezes entre valores parecidos | Peça que ele cite o trecho literalmente e depois confira |
| Ele nunca diz "não sei" | Ele foi feito para responder | Peça que ele diga quando a fonte não cobre a pergunta |

## Termos-chave

**Alucinação** (*hallucination*): saída fluente e confiante que nenhuma fonte sustenta.

**Fundamentação** (*grounding*): colocar conteúdo confiável à frente do modelo e pedir que ele responda
a partir dele.

**Citação** (*citation*): um apontamento de uma afirmação da resposta para a fonte de onde ela veio.
