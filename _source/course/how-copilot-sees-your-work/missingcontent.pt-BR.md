---
title: Por que o Copilot não encontrou um arquivo
source: 9b7a56d1
---
## TL;DR

"Ele não encontrou o arquivo óbvio" é a reclamação mais comum sobre o Copilot, e raramente a culpa é do
modelo. Antes de o modelo escrever qualquer coisa, o Copilot pesquisa, e uma busca só retorna o que ela
consegue alcançar. Quatro causas cobrem quase todas as falhas: **permissões** (você consegue abrir o
arquivo?), **local** (ele fica num lugar que o Copilot pesquisa?), **formato** (ele pôde ser indexado?) e
**idade** (ele já foi indexado?). Percorra-as nessa ordem.

## Por que isso importa

Quando uma busca não encontra um documento, a resposta não diz *"não consegui encontrar"*. Ela responde com
fluência a partir do que encontrou: algo mais raso, mais antigo ou mais genérico do que deveria. Reformular
raramente ajuda, porque o problema não é a pergunta.

## Como funciona

O Copilot pesquisa o **índice semântico** da Microsoft para o conteúdo da sua organização
({{topic:tenantgrounding}}). Cada causa é uma forma de um arquivo ficar de fora desse índice, ou de fora
para você.

**1. Permissões.** O Copilot só usa o que você mesmo poderia abrir ({{topic:visibility}}). Confira
clicando no link.

**2. Local.** O índice cobre arquivos no SharePoint e no OneDrive, e a sua própria caixa de correio. A
Microsoft lista lugares que ele **não** cobre, entre eles caixas de correio compartilhadas, caixas de
correio que você abre em nome de outra pessoa e e-mails ou conteúdo do SharePoint arquivados. Um arquivo
guardado só no seu computador ou numa unidade de rede não está no Microsoft 365, então não está no índice.
Um administrador também pode excluir da pesquisa um site do SharePoint confidencial, e isso o exclui do
Copilot também.

**3. Formato.** O índice é montado a partir de **texto**. A Microsoft lista documentos do Word,
apresentações do PowerPoint, PDFs, páginas do SharePoint e arquivos do OneNote entre os tipos compatíveis.
<!-- verified tenant=2026-10 -->
A documentação indicada não diz como o índice trata um PDF digitalizado que é só a imagem de uma página,
sem texto nenhum. Considere improvável que uma digitalização seja encontrada pelo conteúdo.
<!-- /verified -->

**4. Idade.** A indexação leva tempo, e o atraso varia conforme o lugar.
<!-- verified tenant=2026-10 -->
A Microsoft diz que os e-mails são indexados quase em tempo real, e que alterações num documento já
indexado são captadas imediatamente. Um documento **novo** num site do SharePoint que duas ou mais pessoas
conseguem acessar é indexado **diariamente**, então um procedimento carregado hoje de manhã pode só ser
encontrado amanhã.
<!-- /verified -->

Um quinto caso não é uma falha: o arquivo foi encontrado, mas outra coisa ficou mais bem classificada.
Citar o documento pelo nome no seu prompt costuma resolver.

## Na prática na In Company

Você pergunta ao Copilot Chat:

> *Qual procedimento cobre o teste hidrostático durante a etapa Assembly & Testing, e o que ele diz sobre o tempo
> de patamar?*

A resposta descreve o teste hidrostático em termos gerais e não cita nada da In Company. Você sabe que a
instrução de trabalho `SWI70000402` existe. Percorra a lista:

| Causa | Conferência | O que você descobre |
|---|---|---|
| Permissões | Você consegue abrir o arquivo? | Sim, pela biblioteca Controlled Documents |
| Local | Onde ele fica? | Na biblioteca, que é indexada. (A cópia que você costuma usar, na **caixa de correio compartilhada** da planta, nunca seria.) |
| Formato | É um PDF de verdade? | Sim, com texto que você consegue selecionar |
| Idade | Quando foi publicado? | **Hoje de manhã**, como arquivo novo |

Então é a idade. Espere até amanhã, ou dê o arquivo ao Copilot agora:

> *Usando a `SWI70000402` anexada, o que ela diz sobre o tempo de patamar do teste hidrostático?*

Anexar o documento pula a busca. Quando você sabe qual arquivo responde à pergunta, aponte o Copilot para
ele. A busca serve para quando você não sabe.

## Como usar bem

- **Repare quando falta uma citação.** Uma resposta genérica e sem citações sobre o seu próprio trabalho
  geralmente significa que a busca não encontrou nada útil.
- **Cite ou anexe o documento** quando você souber qual é. Isso elimina as quatro causas.
- **Percorra a lista na ordem.** Conferir as permissões leva dez segundos.
- **Relate ao responsável um site que deveria ser pesquisável e não é**, em vez de contornar o problema.

<!-- verified tenant=2026-10 -->
No Copilot Chat na web, você também pode direcionar uma pergunta para uma **biblioteca ou pasta** do
SharePoint, anexando-a ou colando o link dela. O Copilot então pesquisa nesse lugar.
<!-- /verified -->

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| Resposta genérica, sem citação da In Company | A busca não encontrou nada relevante | Cite ou anexe o documento |
| Nada da caixa de correio da planta é encontrado, nunca | Caixas de correio compartilhadas não são indexadas | Salve o arquivo numa biblioteca, ou anexe-o |
| Um documento publicado hoje não é encontrado | Ainda não foi indexado | Anexe-o, ou pergunte amanhã |
| Um certificado digitalizado nunca é encontrado pelo conteúdo | Não há nada legível para indexar | Abra-o e pergunte sobre ele diretamente |
| Um site inteiro nunca aparece | Excluído da pesquisa, ou sem acesso | Pergunte ao responsável pelo site qual dos dois |

## Termos-chave

**Índice** (*index*): o mapa pesquisável do conteúdo da sua organização, que o Copilot pesquisa antes de
responder.

**Indexado** (*indexed*): incluído nesse mapa. Conteúdo que não está indexado não pode ser encontrado pela
busca, mesmo que você consiga abri-lo.
