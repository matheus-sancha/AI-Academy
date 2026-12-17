---
title: O que não colar
source: aeb6fa76
---
## TL;DR

Antes de colar um documento num assistente, pergunte três coisas. **Que assistente é este?** O Copilot
conectado com a sua conta de trabalho mantém o seu conteúdo sob as proteções da sua organização; um site de
IA para consumidores, incluindo o Copilot pessoal, não. **Que rótulo o arquivo tem?** Um rótulo de
confidencialidade diz como a sua organização o classifica, e o Copilot respeita a proteção dele. **Ele está
coberto por um contrato?** Documentos de clientes e fornecedores podem vir com termos. Confira antes, não
depois.

## Por que isso importa

Colar é o único passo em que é *você* quem move o conteúdo, não o Copilot. {{topic:visibility}} trata do
Copilot ficar dentro das permissões; o que você cola vai para onde você o colocar. O risco comum não é um
vazamento dramático. É a especificação de um cliente resumida num chatbot pessoal, no celular: fácil de
fazer, difícil de desfazer.

## Como funciona

### Em que assistente você está

- **O Copilot conectado com a sua conta de trabalho** funciona sob a **proteção de dados empresariais**
  (*enterprise data protection*): a Microsoft diz que prompts e respostas recebem a mesma proteção
  contratual que os e-mails e arquivos da sua organização, e não são usados para treinar os modelos de
  base.
- **Um site de IA para consumidores** é outro produto, com outros termos. As próprias ferramentas de
  conformidade da Microsoft agrupam o Microsoft Copilot para consumidores com o ChatGPT e o Google Gemini,
  como aplicativos de IA de fora da sua organização.

<!-- verified tenant=2026-10 -->
O aplicativo Copilot, o Copilot no Edge e o Copilot no Outlook e no Teams podem ser conectados com uma
conta Microsoft pessoal, além da de trabalho. Antes de colar qualquer coisa do trabalho, confira qual conta
aparece.
<!-- /verified -->

O que você digita no Copilot de trabalho também fica guardado: prompts e respostas são armazenados no seu
histórico de atividades, sob as regras de retenção da sua organização, e a equipe de conformidade pode
pesquisá-los, como faz com os e-mails.

### O que significa um rótulo de confidencialidade

Um **rótulo de confidencialidade** (*sensitivity label*) é um selo que a sua organização define, como
*General* ou *Confidential*, e que acompanha o arquivo aonde quer que ele vá.

<!-- unknown since=2026-12 -->
Você o vê na barra de título do aplicativo ou no botão **Confidencialidade** (*Sensitivity*), às vezes
como um cabeçalho ou uma marca d'água.
<!-- /unknown -->

Alguns rótulos **criptografam** o arquivo, limitando quem pode abri-lo e se essas pessoas podem copiar
dele.

O Copilot trabalha com rótulos de três formas:

- **Ele respeita a criptografia.** Se um rótulo criptografa um arquivo, o Copilot só usa conteúdo dele se
  você tiver permissão para **copiar** daquele arquivo, e não só para visualizá-lo.
- **Ele mostra o rótulo a você.** Quando uma resposta no Copilot Chat se baseia em vários arquivos, você vê
  o rótulo mais restritivo entre eles.
- **O conteúdo novo pode herdá-lo.** O que o Copilot cria a partir de arquivos rotulados pode levar o
  rótulo mais restritivo.

Um rótulo não impede *você* de colar em outro lugar um texto que você tem permissão para copiar. Esse
julgamento é seu.

> [!WARNING]
> Nunca rebaixe nem remova um rótulo para fazer o Copilot trabalhar com um arquivo. A sua organização
> geralmente pede uma justificativa quando um rótulo é rebaixado, e consegue ver a mudança.

### O que os contratos cobrem

Especificações de clientes, certificados de fornecedores e tudo o que está sob um acordo de
confidencialidade podem ter termos sobre onde podem ser processados. Esses termos estão no contrato, e
nenhuma configuração consegue dizer o que eles dizem. Se um documento veio de um cliente ou fornecedor,
pergunte ao responsável por ele antes de colocá-lo em qualquer ferramenta de IA.

## Na prática na In Company

Você está se preparando para uma revisão do projeto `PRJ-2031` e tem três coisas para resumir:

| Documento | Rótulo | Onde | Veredicto |
|---|---|---|---|
| Instrução de trabalho `SWI70000318` | *General* | Copilot de trabalho | Tudo certo |
| A especificação do cliente para o `PRJ-2031` | *Confidential* | Copilot de trabalho | Confira antes o contrato com o cliente; se for permitido, o rótulo acompanha o resumo |
| O certificado de material de um fornecedor | Nenhum | Um site de IA gratuito no seu celular | Não: assistente errado, qualquer que seja o rótulo |

As pessoas erram a segunda linha no sentido contrário. O Copilot de trabalho é a ferramenta *certa* para
um arquivo confidencial, se o contrato permitir. Copiar o texto para uma ferramenta pessoal para "escapar"
do rótulo é que é o erro.

## Como usar bem

- **Confira a conta antes de colar pela primeira vez.** Conta de trabalho, Copilot de trabalho.
- **Leia o rótulo antes de resumir.** Ele está na barra de título; leva um segundo.
- **Trate "sem rótulo" como "ainda não classificado"**, não como "público".
- **Pergunte antes de colocar documentos de clientes ou fornecedores em qualquer ferramenta de IA**,
  inclusive no Copilot de trabalho.
- **Lembre-se de que um texto dentro de um documento pode tentar dar instruções ao Copilot**
  ({{topic:anatomy}}).

## Armadilhas

| Sintoma | Causa | Correção |
|---|---|---|
| O Copilot não usa um arquivo que você consegue abrir | Um rótulo com criptografia permite que você o visualize, mas não que copie dele | Esperado; peça mais direitos ao responsável, se precisar |
| Um resumo que você fez tem um rótulo que você não escolheu | Ele herdou o rótulo mais restritivo das fontes dele | Mantenha-o; ele está descrevendo o que entrou |
| Você colou conteúdo de trabalho num chatbot pessoal | Mesmo aplicativo, conta pessoal | Pare; conte ao seu gestor ou à TI o que foi compartilhado |

## Termos-chave

**Proteção de dados empresariais** (*enterprise data protection*): os termos sob os quais o Copilot de
trabalho trata os seus prompts e respostas, os mesmos dos e-mails e arquivos da sua organização.

**Rótulo de confidencialidade** (*sensitivity label*): uma classificação definida pela organização e
aplicada a um arquivo ou e-mail, que também pode aplicar uma proteção como a criptografia.

**Criptografia (num rótulo)**: proteção que limita quem pode abrir um arquivo e o que essas pessoas podem
fazer com ele.
