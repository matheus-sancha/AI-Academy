---
title: Onde o Copilot no Word deixa a desejar
source: 04237c5d
---
## TL;DR

O Copilot no Word fica fraco em pontos específicos. Há um limite para quanto ele processa por prompt, então
documentos longos perdem detalhes. A qualidade dele é maior em inglês. Ele trabalha com palavras, então um
significado que está só na formatação pode se perder. A Microsoft não diz como ele trata o controle de
alterações, os comentários ou os objetos incorporados. E ele não consegue julgar se algo é verdade.

## Por que isso importa

Essas falhas não se anunciam. Um resumo se lê com a mesma fluidez quando pulou o último terço. Uma reescrita
que perde um **PONTO DE ESPERA** em vermelho parece mais arrumada, não quebrada. Saber onde o Copilot é fraco
diz onde você mesmo precisa ler.

## Como funciona

### Tamanho

As perguntas frequentes da Microsoft dizem que o Copilot no Word tem **um limite de quantas palavras consegue
processar por prompt**. A página sobre o resumo acrescenta que o Copilot leva o documento inteiro em conta,
mas **nem sempre cita o conteúdo do final**. Nenhuma das duas páginas dá o número. Você não precisa dele:
quanto mais longo o documento, mais você pergunta sobre uma seção pelo nome.

### Idioma

O Copilot no Word aceita menos idiomas do que o próprio Word, e a Microsoft diz que a qualidade é **maior em
inglês**. Uma resposta em outro idioma pode ser igualmente fluente, então a fluência não diz nada a você.

### O que não é texto simples

<!-- verified tenant=2026-10 -->
As páginas da Microsoft sobre o Copilot no Word não dizem como ele trata o **controle de alterações**
(*tracked changes*), as **conversas de comentários**, os **objetos incorporados**, como uma tabela do Excel
colada, ou o **texto dentro de imagens**. Não suponha que ele os vê do jeito que você vê na tela.
<!-- /verified -->

A formatação tem a ver com isso. Uma célula vermelha, uma etapa em negrito e maiúsculas, um limite tachado:
cada um carrega um significado para você, mas o Copilot trabalha com as palavras. Diga em palavras o que
importa, ou isso pode não sobreviver a uma reescrita.

### O que ele não consegue abrir

O Copilot trabalha dentro das suas próprias permissões: ele só usa conteúdo que você já poderia abrir
({{topic:visibility}}). Quando um arquivo é criptografado com um rótulo de confidencialidade, ele respeita os
direitos que esse rótulo dá a você ({{topic:sensitive}}). E a sua organização pode desligar o Copilot no Word
por completo, pelas configurações de privacidade das experiências conectadas.

### O que ele não consegue julgar

A Microsoft diz que o Copilot no Word **não consegue entender o significado nem avaliar a exatidão**, e que
ele pode errar ou ler fatos errado. Ele consegue dizer o que o documento diz. Se o documento está certo, é
vigente ou se aplica ao caso continua sendo decisão sua.

## Na prática na In Company

### Revisando um rascunho com controle de alterações

A alteração de engenharia `ECN70000042` foi liberada, e um rascunho da revisão C da `SWI70000318` está
circulando com o controle de alterações ligado. Ele acrescenta uma verificação por ultrassom antes do
revestimento na seção 4 e aperta o limite de porosidade na seção 5. Pedem que você o revise.

O prompt tentador é *"resuma o que mudou nesta revisão"*. Diante da incerteza acima, você não sabe se o
Copilot lê uma exclusão como removida, como ainda presente, ou se a lê de fato. Então:

<!-- unknown since=2026-12 -->
1. **Use as ferramentas de revisão do próprio Word para ver o que mudou.** O controle de alterações e
   **Comparar** (*Compare*) mostram isso com exatidão.
2. **Use o Copilot por seções.** *"Cite literalmente o limite de porosidade da seção 5"*, e depois leia-o no
   próprio lugar, com as marcações à mostra.
3. **Leia você mesmo os números.** Um limite apertado é exatamente o tipo de detalhe que uma paráfrase borra.
<!-- /unknown -->

## Como usar bem

- **Pergunte sobre seções, não sobre documentos longos inteiros.**
- **Resolva ou exiba as alterações controladas de propósito** antes de perguntar, e saiba o que você fez.
- **Leia você mesmo as tabelas e figuras incorporadas.**
- **Diga em palavras**, não com cor ou negrito.
- **Confira com mais cuidado fora do inglês.**
- **Trate "ele não consegue fazer isso" como informação.** Pode ser uma permissão, um rótulo ou uma
  configuração, e a resposta é diferente para cada um.

## Prompts para experimentar

### Tamanho: as últimas seções recebem menos (antes e depois)

**Ponto de partida:** o `SOP70000101` aberto no Word.

**Prompt fraco:**

```text
Resuma este SOP.
```

**O que voltou:** quatro tópicos sobre abrir e registrar uma QN, uma linha sobre *Priority* e nada sobre
*Disposition* ou *Closure*.

**Prompt melhorado:**

```text
Resuma só a seção Disposition deste SOP em três tópicos. Cite literalmente a frase que diz quem decide a disposição.
```

**Confira:** a citação está em *Disposition* e aponta o engenheiro de qualidade designado para a QN.

### Formatação: um ponto de espera marcado só em vermelho

**Ponto de partida:** um trecho cujos pontos de espera, as etapas 3 e 6, aparecem só em texto vermelho e em
negrito, selecionado.

```text
Reescreva este trecho de forma mais curta. As etapas 3 e 6 são pontos de espera. Comece cada uma dessas etapas com as palavras "PONTO DE ESPERA:" e mantenha-as na reescrita.
```

<!-- unknown since=2026-12 -->
**Confira:** escolha **Inserir abaixo** (*Insert below*) ({{topic:wordmake}}) e conte os pontos de espera nas
duas versões.
<!-- /unknown -->

### Idioma: uma resposta fluente em português

**Ponto de partida:** a `SWI70000318` aberta no Word.

```text
Responda em português: qual é a espessura mínima do revestimento na seção 5? Cite também a frase original em inglês, exatamente como está no documento.
```

**Confira:** encontre a frase em inglês na seção 5, e veja se a resposta em português mantém *em todos os
pontos de medição*.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| O resumo vai ficando ralo perto do fim | O limite por prompt, e menos citações do conteúdo do final | Pergunte sobre as últimas seções pelo nome |
| Uma reescrita perdeu um **PONTO DE ESPERA** | O significado estava na formatação | Diga-o em palavras, depois reescreva |
| *"O que mudou?"* dá uma lista confiante e errada | Não está documentado como ele lê o controle de alterações | Use as ferramentas de revisão e de comparação do Word |
| O Copilot não trabalha num arquivo | O rótulo dele restringe o que você pode fazer, ou o Copilot está desligado | Pergunte a quem é responsável pelo rótulo ou pela configuração |

## Termos-chave

**Limite por prompt**: o teto de quantas palavras o Copilot no Word processa numa solicitação.

**Controle de alterações** (*tracked changes*): o registro de edições do Word. Não está documentado como o
Copilot o trata.

**Rótulo de confidencialidade**: a classificação que a sua organização dá a um arquivo, e que pode limitar o
que o Copilot faz com ele.
