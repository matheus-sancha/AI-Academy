---
title: Colocando a caixa de entrada em dia
source: c183517a
---
## TL;DR

<!-- unknown since=2026-12 -->
Depois de um tempo fora, a pergunta útil é *"o que precisa de mim?"*. O recurso **Priorização**
(*Prioritize*) do Copilot marca os e-mails recebidos como de prioridade alta, normal ou baixa e diz por quê.
Você pode ensinar a ele o que importa para você. Duas coisas o limitam: ele só marca os e-mails que chegam
depois que você o liga, e não tem como saber quais das suas conversas realmente importam. As marcações dele
são onde a triagem começa, não onde ela termina.
<!-- /unknown -->

## Por que isso importa

Uma semana fora pode deixar centenas de mensagens. Algumas não podem esperar, e nem sempre parecem
urgentes: um *"você pode confirmar?"* de duas linhas, vindo da pessoa certa, importa mais do que um boletim
longo. O Copilot ordena pelo que *parece* importante. Se de fato é importante, depende do que é
responsabilidade sua.

## Como funciona

### O que a priorização faz

A Microsoft: o Copilot *"analisa os seus e-mails à medida que chegam à sua caixa de entrada e atribui a
eles uma prioridade (alta, baixa, normal) com base numa lista de fatores, como as pessoas na conversa, os
cargos delas, o conteúdo do e-mail e mais."* Ele *"tende a marcar como mais importantes os e-mails em que
uma ação sua é necessária."*

<!-- verified tenant=2026-10 -->
Os e-mails de prioridade alta mostram uma **seta para cima** na lista de mensagens. Abra um deles e o
Copilot mostra algumas linhas explicando por que acha que a mensagem importa para você. Você pode filtrar e
ordenar a lista por prioridade.
<!-- /verified -->

A explicação permite que você discorde de uma marcação em segundos, em vez de aceitá-la sem questionar.

### Ensinando o que importa

<!-- verified tenant=2026-10 -->
<!-- unknown since=2026-12 -->
Vá em **Configurações** (*Settings*) > **Copilot** > **Priorizar** (*Prioritize*) e descreva o que
importa para você. Os exemplos da Microsoft incluem *"É do meu gerente"* e *"É sobre uma reclamação de
cliente"*. Ligado num lugar, o recurso funciona em todos os Outlook que você usa. O caminho foi conferido
na interface em inglês; os nomes em português, ainda não.
<!-- /unknown -->
<!-- /verified -->

A Microsoft recomenda frases (*"é de…"*, *"menciona…"*, *"contém…"*) em vez de palavras soltas. Escreva-as
do jeito que você orientaria um colega que fosse cuidar da sua caixa de entrada ({{topic:clarity}}).

### O que ela não marca

A Microsoft lista o que a priorização deixa de lado:

- e-mails em qualquer pasta que não seja a caixa de entrada, incluindo os que as suas próprias regras
  movem;
- mensagens que o remetente marcou como de baixa importância;
- respostas automáticas de ausência e convites de reunião;
- mensagens criptografadas e mensagens muito curtas;
- **tudo o que chegou antes de você ligá-la.** Ela não volta aos e-mails mais antigos.

O último item decide como você a usa: ligue-a antes de sair, não na manhã em que voltar.

## Na prática na In Company

O controlador de documentos da In Company voltou depois de uma semana fora. Ele ligou a priorização um mês
atrás e ensinou a ela duas frases:

```text
É sobre um documento controlado com a data de revisão vencida
```

```text
Menciona SOP70000114, SWI70000318 ou TDS70000044
```

**As marcações.** Seis mensagens têm uma seta para cima. Quatro fazem sentido: a resposta sobre o
`SOP70000114`, uma pergunta de um auditor e duas mensagens com pedidos claros. Uma é um boletim de
engenharia que menciona a `SWI70000318`. A explicação mostra que ela bateu com a frase e nada mais. A
sexta, um acompanhamento de reunião que cita o controlador numa lista de ações, merece a seta.

**O que não tem seta.** O controlador sabe duas coisas que o Copilot não sabe:

- O responsável pela folha de dados ia confirmar a retirada da `TDS70000044`. A resposta dele tem duas
  palavras: *"Confirmado, retirar."* Uma mensagem muito curta não é marcada. Uma busca pelo nome do
  responsável a encontra.
- Os avisos de fluxo de trabalho do Teamcenter vão para uma pasta, por uma regra do próprio controlador. A
  priorização não olha ali. O controlador abre a pasta e descobre que a revisão C da `SWI70000318` está
  pronta para liberação.

O Copilot reduziu a pilha a uma lista curta. As duas mensagens que encerraram dois dos três documentos não
estavam nela.

## Como usar bem

- **Ligue a priorização antes de precisar dela.** Ela só marca os e-mails que chegam depois.
- **Ensine-a com frases**, não com palavras soltas.
- **Leia a explicação** antes de confiar numa marcação ou descartá-la.
- **Procure as respostas que você está esperando**, seja qual for a marcação delas.
- **Confira as pastas que as suas regras preenchem.** A priorização só olha a caixa de entrada.

## Prompts para experimentar

<!-- unknown since=2026-12 -->
**Ensine a priorização.** *Ponto de partida:* **Configurações** (*Settings*) > **Copilot** > **Priorizar**
(*Prioritize*).
<!-- /unknown -->

```text
Pede que eu confirme, revise ou retire um documento controlado
```

*Confira:* depois de um dia, leia a explicação em algumas mensagens marcadas.

**Antes e depois: uma palavra solta.** *Ponto de partida:* a mesma configuração.

```text
SWI70000318
```

*Resultado:* todos os boletins e avisos que citam o documento, marcados como de prioridade alta.
*Melhorado:*

```text
Pede que eu faça alguma coisa sobre a SWI70000318
```

*Confira:* o próximo boletim não deve bater com a frase.

**A resposta que você está esperando.** *Ponto de partida:* o Copilot Chat no Outlook ({{topic:m365chat}}).

```text
Encontre a resposta mais recente sobre a retirada da TDS70000044. Cite-a literalmente e informe o
remetente e a data.
```

*Confira:* procure você mesmo o nome do responsável antes de agir com base na resposta.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Nada da semana passada está marcado | Ela só marca os e-mails recebidos depois de ser ligada | Ligue-a antes de um tempo fora |
| Uma resposta de duas palavras de que você precisava não está marcada | Mensagens muito curtas são ignoradas | Procure as pessoas de quem você está esperando resposta |
| Um e-mail importante numa pasta não tem marcação | Só a caixa de entrada é priorizada | Confira as pastas que as suas regras preenchem |
| Um boletim está marcado como de prioridade alta | Ele bateu com uma frase que você ensinou | Leia a explicação; deixe a frase mais precisa |
| Uma mensagem criptografada não tem marcação | E-mails criptografados são ignorados | Abra você mesmo os e-mails criptografados |

## Termos-chave

<!-- unknown since=2026-12 -->
**Priorização** (*Prioritize*): o recurso do Copilot que marca os e-mails recebidos como de prioridade
alta, normal ou baixa e explica por quê.
<!-- /unknown -->

**Triagem** (*triage*): decidir o que tratar agora, o que deixar para depois e o que não tratar.

**Regra** (*rule*): uma configuração do Outlook que age automaticamente sobre os e-mails recebidos, por
exemplo movendo-os para uma pasta.
