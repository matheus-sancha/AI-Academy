---
title: Você só vê o que já poderia abrir
source: f4f6e2c2
---
## TL;DR

O Copilot trabalha **dentro das permissões que você já tem**. Ele só lê conteúdo que você mesmo poderia abrir,
então não consegue mostrar um documento cujo acesso seria negado a você se clicasse no link, e usá-lo nunca
amplia o seu acesso. O outro lado dessa regra importa tanto quanto: tudo o que está **compartilhado em
excesso** fica muito mais fácil de encontrar, porque o Copilot pesquisa isso por você. O Copilot não cria
erros de compartilhamento. Ele encontra os que sempre estiveram lá.

## Por que isso importa

As pessoas se preocupam com o Copilot de duas formas opostas. Algumas acham que ele vê tudo. Outras acham
que tudo o que ele mostra deve ser para elas. As duas estão erradas.

Ele vê o que *você* vê. Mas "você consegue ver" e "era para você" não são a mesma coisa. Uma pasta
compartilhada com a empresa inteira por engano sempre esteve aberta para você. Você só nunca soube onde
procurar. O Copilot sabe.

## Como funciona

A regra da Microsoft é curta: o Copilot só mostra dados da organização sobre os quais **você tem pelo
menos permissão de visualização**, usando os mesmos controles de acesso do resto do Microsoft 365:
permissões de site, links de compartilhamento, participação em equipes do Teams, acesso a caixas de
correio. Cada solicitação fica restrita à pessoa que pergunta.

```mermaid
flowchart TB
  Q["Sua pergunta"] --> S{"Você conseguiria abrir<br/>este documento?"}
  S -- Sim --> U["O Copilot pode usá-lo"]
  S -- Não --> X["O Copilot nunca o vê<br/>por você"]
```

Daí vêm três coisas.

**1. Duas pessoas, duas respostas.** Você e um colega de outra equipe podem fazer exatamente a mesma
pergunta e receber respostas diferentes, porque cada busca só alcançou o que aquela pessoa consegue abrir.
Nenhuma das respostas está com defeito. Compare as citações, não a redação.

**2. Ausência não é prova.** Se o Copilot não menciona um documento, pode ser que ele não exista, ou que
esteja num lugar ao qual você não tem acesso. O Copilot não tem como dizer qual dos dois, porque, do seu
lado, os dois casos parecem idênticos.

**3. O compartilhamento excessivo é encontrado, não criado.** Se um site, uma pasta ou um arquivo está
compartilhado de forma mais ampla do que deveria, o Copilot o usa como qualquer outra coisa que você
consegue abrir. A Microsoft deixa a responsabilidade onde ela sempre esteve: em permissões definidas para
que as pessoas certas, e só elas, tenham acesso.

A Microsoft observa que o mesmo vale para o acesso dado a pessoas de fora da empresa, por exemplo por meio
de um canal compartilhado no Teams. Tudo o que é compartilhado com elas conta como algo que elas podem
abrir.

## Na prática na In Company

### O rascunho que você não consegue ver

A equipe de engenharia está preparando a revisão C da instrução de trabalho `SWI70000318` no próprio site
do SharePoint. O pessoal da produção não tem acesso a ele, e a revisão B liberada está publicada na
biblioteca Controlled Documents, que todos podem ler.

Um supervisor de produção pergunta:

> *O que a versão mais recente da SWI70000318 diz sobre a espessura do revestimento?*

O Copilot responde a partir da **revisão B**: no mínimo 3,0 mm em todos os pontos de medição, seção 5. O
rascunho nunca aparece, e isso está correto. O supervisor não consegue abrir o site da engenharia, então a
busca nunca chegou até ele. Um engenheiro que fizesse a mesma pergunta poderia receber uma resposta que
menciona o rascunho, do mesmo Copilot.

As citações mostram por quê. A do supervisor aponta para o PDF liberado. A do engenheiro aponta para um
arquivo num site de rascunhos, o que deveria fazê-lo parar: um rascunho não é o procedimento.

### O rascunho que todos conseguem ver

Agora suponha que alguém tenha compartilhado o site da engenharia com *todos da organização*, para
facilitar uma revisão, e nunca tenha desfeito isso. O supervisor faz a mesma pergunta, e desta vez o
Copilot reproduz a revisão C, não liberada, com uma citação.

Nada mudou no Copilot. O acesso sempre esteve lá. O Copilot só o encontrou.

> [!IMPORTANT]
> Quando o Copilot mostrar algo que você se surpreende por ter acesso (um rascunho, um arquivo de salários,
> a investigação de outra equipe), não use e não encaminhe. Avise o responsável pelo site ou pelo arquivo de
> que ele está compartilhado em excesso. É a coisa mais útil que o Copilot pode fazer pela sua organização
> naquele dia.

## Como usar bem

- **Confira onde uma citação está**, não só o que ela diz. Um arquivo numa pasta de rascunhos ou pessoal
  não é um documento liberado, por melhor que responda à pergunta.
- **Quando uma resposta for diferente da de um colega, compare as citações.** A diferença geralmente é de
  acesso, não do Copilot.
- **Não leia o silêncio como "não existe".** Pergunte ao responsável pelo documento, ou pesquise na
  biblioteca em que você espera encontrá-lo.
- **Relate o compartilhamento excessivo quando o encontrar.** O Copilot o torna visível, e isso é útil.

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| O Copilot cita um documento que você não sabia que existia, e que não deveria ver | Compartilhamento excessivo que sempre esteve lá | Não use; avise o responsável |
| A resposta de um colega cita um documento que a sua não cita | Permissões diferentes | Esperado; peça o documento a ele se você precisar |
| Você conclui que não existe procedimento porque o Copilot não encontrou nenhum | Ele só consegue pesquisar o que você consegue abrir | Pergunte ao responsável ou confira a biblioteca diretamente |

## Termos-chave

**Permissões** (*permissions*): quem pode abrir um arquivo, site, chat ou caixa de correio. O Copilot
herda as suas e nunca vai além delas.

**Compartilhamento excessivo** (*over-sharing*): conteúdo compartilhado de forma mais ampla do que deveria,
por exemplo com todos da organização.

**Documento liberado** (*released document*): a versão aprovada de um documento controlado, por oposição a
um rascunho.
