---
title: Microsoft Copilot Chat
intro: O assistente que não fica dentro de nenhum documento específico — aonde você vai quando a pergunta envolve toda a sua semana de trabalho.
source: 905488dd
---
## Para que serve este módulo

Cada um dos módulos de aplicativos que vêm a seguir coloca o Copilot dentro de um documento: o relatório no
Word, a tabela no Excel, a conversa por e-mail no Outlook. Este módulo trata do assistente que não fica
dentro de nenhum deles. O Microsoft Copilot Chat é aonde você vai quando não sabe qual documento tem a
resposta, ou quando a resposta está espalhada pela sua semana: qual procedimento cobre uma etapa, o que
aconteceu num trabalho, o que você perdeu.

É uma lição só, porque o Chat em si é simples. O que exige critério é saber *a partir do que* ele está
respondendo: os documentos da sua organização, a web ou só o que você deu a ele. As citações dizem isso, e a
maioria das pessoas nunca as abre.

## Antes de começar

{{module:how-copilot-sees-your-work}}. Este módulo pressupõe que você sabe que o Copilot pesquisa o seu
conteúdo de trabalho dentro das suas permissões, e que você lê as citações como parte da resposta.
{{module:prompting}} vale para toda pergunta que você faz no Chat.

Reserve cerca de 20 minutos.

## O que você vai conseguir fazer

Ao final deste módulo, você deve conseguir:

- encontrar o Copilot Chat e conferir se ele está pesquisando o seu conteúdo de trabalho, não só a web;
- escolher o Chat, e não um aplicativo, para perguntas que envolvem vários documentos ou conversas;
- perguntar ao Chat qual documento cobre um procedimento, e conferir a citação antes de usar a resposta;
- reconhecer uma resposta só da web a uma pergunta de trabalho, e corrigi-la anexando o documento;
- usar o Chat para juntar as informações de um trabalho espalhadas por e-mails e chats, e tratar o
  resultado como um mapa, não como um registro.

## O fio condutor deste módulo

Todos os exemplos vêm da In Company, a fabricante fictícia em torno da qual este curso foi construído. Veja
o [cenário](../scenario/index.html) para conhecer a empresa e seus documentos.

O exemplo trabalhado é uma única pergunta: *qual documento cobre a preparação de solda e a inspeção do
revestimento?* O Chat encontra a instrução de trabalho `SWI70000318` e uma página de resumo no site
Standards, e a lição mostra como a citação diz qual das duas usar. A mesma pergunta, respondida a partir da
web, mostra como é uma resposta errada e convincente a uma pergunta de trabalho.

## Autoavaliação

Responda a estas perguntas antes de seguir em frente. Cada resposta explica o raciocínio, não só o
veredicto.

<details>
<summary>1. Você precisa saber qual procedimento cobre o teste hidrostático, mas não sabe o número dele. Você abre o Word e pergunta ao Copilot ali, ou usa o Copilot Chat? Por quê?</summary>

O Copilot Chat. O Copilot no Word trabalha com o documento que você tem aberto, e você ainda não sabe qual
documento deveria ser. O Chat é para perguntas que envolvem mais de um arquivo: descobrir qual documento
cobre algo e depois conferi-lo. Quando souber que é a `SWI70000402`, você pode abri-la e trabalhar nela no
Word. Releia {{topic:m365chat}}.
</details>

<details>
<summary>2. O Chat dá a você uma resposta clara e bem estruturada sobre a preparação de solda que nunca menciona um documento da In Company. Quais são as duas explicações prováveis, e como você as diferencia?</summary>

Ou ele não pesquisou o seu conteúdo de trabalho e respondeu a partir da web (a fundamentação no trabalho
está desligada, ou você está conectado com uma conta pessoal), ou pesquisou e não encontrou nada útil. O
teste do PRJ-2031 diferencia as duas: se o Chat consegue listar e citar os seus arquivos, a pesquisa está
ligada e a falha é o segundo caso. De qualquer forma, a correção é a mesma: anexe o documento e pergunte
sobre o arquivo. Uma resposta fluente não é uma resposta fundamentada. Releia {{topic:m365chat}}, e
{{topic:missingcontent}} para o segundo caso.
</details>

<details>
<summary>3. Um colega diz que o Copilot Chat "não consegue ver os arquivos dele", e o seu claramente consegue. O dele está com defeito?</summary>

Não necessariamente. Duas configurações explicam isso com mais frequência do que um defeito: a
fundamentação no trabalho desligada, ou um Copilot conectado com uma conta pessoal, que não alcança o
conteúdo de trabalho de jeito nenhum. Nos dois casos, ele responde a partir da web e do que a pessoa cola,
carrega ou tem aberto. Ela pode fazer o teste do PRJ-2031 e conferir as duas coisas. Se estiverem certas,
talvez os arquivos sejam simplesmente arquivos que ela não consegue abrir. Releia {{topic:m365chat}}, e
{{topic:visibility}} para o último caso.
</details>

<details>
<summary>4. O Chat responde a *"qual documento cobre a inspeção da preparação de solda?"* citando tanto a `SWI70000318` quanto a página Weld Overlay Acceptance Criteria. Qual você usa, e como sabe?</summary>

A instrução de trabalho. Você sabe porque abriu as citações: a página do site Standards diz que a instrução
de trabalho prevalece onde as duas divergem, o que faz dela um resumo do procedimento, não o procedimento.
Depois confira se você está olhando a revisão liberada e se as seções 4 e 5 dizem o que a resposta afirma.
Sem abrir as citações, as duas parecem ter a mesma autoridade. Releia {{topic:m365chat}}, e
{{topic:tenantgrounding}} para entender por que respostas fundamentadas erram desse jeito.
</details>

<details>
<summary>5. Você pergunta ao Chat o que aconteceu no PRJ-2031 esta semana, e ele lista quatro perguntas em aberto, com nomes. Você pode encaminhar essa lista ao gerente do projeto do jeito que está?</summary>

Ainda não. A lista é um mapa de onde procurar: cada item veio de um e-mail ou chat que ela cita, e um resumo
pode juntar, omitir ou atribuir à pessoa errada o que foi dito. Abra as mensagens citadas, confira cada item
e quem o levantou, e depois envie como um resumo seu. Quem responde pelo que você encaminha é você, não o
Copilot. Releia {{topic:m365chat}}, e {{topic:rai}} para a responsabilidade.
</details>
