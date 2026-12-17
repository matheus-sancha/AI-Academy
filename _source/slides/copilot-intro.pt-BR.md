---
title: Como usar o Copilot
level: basic
---

# Como usar o Copilot
Uma introdução ao Microsoft Copilot no Chat, Word, Excel, PowerPoint, Outlook e Teams

Notes:
Esta apresentação leva de 20 a 30 minutos, cerca de dois minutos por slide. Ela apresenta os hábitos que o nível Basic do curso ensina e, no final, encaminha as pessoas para esse nível.

Todos os exemplos usam a In Company, a fabricante fictícia de equipamentos submarinos do curso: seus documentos, números de peça e notificações de qualidade são inventados. Diga isso logo no início, para que ninguém vá procurar os documentos.

A mensagem para levar da sala: o Copilot é rápido e fluente, nem sempre está certo, e alguns hábitos fazem valer a pena usá-lo.

Os nomes de botões e menus aparecem primeiro em português, com o nome em inglês entre parênteses. Os nomes em português ainda não foram conferidos na interface em português; se a sua tela mostrar outro nome, use o da tela.

## O que é o Copilot
<!-- from: llm -->
- Um assistente construído sobre um modelo de linguagem grande (LLM)
- O modelo prevê o próximo trecho de texto, um pedaço pequeno de cada vez
- Ele não guarda nada entre uma solicitação e outra: um chat parece contínuo porque o Copilot reenvia a conversa a cada vez
- Ele não tem uma etapa de checagem de fatos: uma resposta errada não lhe custa mais esforço do que uma certa
- Ele nunca viu os documentos da In Company, a menos que eles cheguem até ele junto com a sua pergunta

Notes:
Tudo o que o Copilot faz, responder a uma pergunta, resumir uma instrução de trabalho, redigir um e-mail, é uma única habilidade: dado um texto, prever o que vem a seguir.

Isso explica a maioria das surpresas. Ele responde diferente na segunda vez, porque a previsão é probabilística. Ele escreve um número de documento plausível, porque um número de documento plausível é o que vem a seguir. Ele se sai melhor com um exemplo, porque exemplos mudam o que é provável.

O que ele tem é um ótimo senso do que parece certo. Isso o torna útil, e é exatamente por isso que você continua conferindo o trabalho dele.

Lição: {{topic:llm}}.

## Por que ele inventa coisas
<!-- from: hallucination -->
- Uma **alucinação** é uma resposta confiante, fluente e errada
- **Preencher uma lacuna**: nada do que ele tem à frente cobre a pergunta, então ele escreve o que é provável
- **Misturar**: ele combina o que já viu sobre um assunto em algo que soa como padrão
- **Ler errado**: o documento certo estava lá, e ele pegou a linha ou o valor errado
- A correção é a **fundamentação** (*grounding*): dê a fonte e peça que ele responda só a partir dela, com citações

Notes:
Uma alucinação não é um defeito. O modelo escreve o que é provável, e um limite com cara de plausível é provável. Reformular a pergunta não resolve, e um modelo melhor só reduz o problema.

O exemplo do curso: com a instrução de trabalho SWI70000318 anexada, alguém pergunta o que ela exige antes de liberar uma superfície de vedação revestida. A resposta cita 1,5 mm, que é a tabela das superfícies que não são de vedação: as superfícies de vedação admitem 0,8 mm. Isso é ler errado. Ela também diz que os resultados vão no apêndice B, e o documento não tem apêndice B. Isso é misturar, e é o caso perigoso, porque parece um detalhe útil.

A fundamentação muda o que é provável: com o texto real à frente, o modelo tem muito mais chance de reproduzi-lo do que de inventar. Não é garantia, e é por isso que as citações importam.

Lição: {{topic:hallucination}}.

## Onde o Copilot está
<!-- from: m365chat, tenantgrounding -->
- **Copilot Chat**: na web em `copilot.cloud.microsoft`, no aplicativo Microsoft Copilot, no Edge e no Teams e no Outlook
- **Word, Excel e PowerPoint**: para o arquivo que você tem aberto
- **Outlook e Teams**: para o e-mail, o chat ou a reunião à sua frente
- Conectado com a sua conta de trabalho, ele pesquisa seus documentos, e-mails, chats e reuniões, dentro das suas permissões
- Use o Chat quando você não sabe qual arquivo tem a resposta, e o aplicativo quando você sabe

Notes:
O Copilot Chat é o assistente que não fica dentro de nenhum documento específico. Ele responde a partir do seu conteúdo de trabalho, da web e do que você der a ele. É ali que a fonte mais importa: a mesma pergunta pode voltar fundamentada nos seus procedimentos, ou como um resumo fluente do que diz a internet. As citações mostram qual das duas você recebeu.

Nos aplicativos, o Copilot trabalha com o que está à sua frente: o documento, a pasta de trabalho, a apresentação, o e-mail, a reunião.

Entre sempre com a sua conta de trabalho, não com uma pessoal. O porquê aparece no slide sobre o que não colar.

Lições: {{topic:m365chat}} e {{topic:tenantgrounding}}.

## Um bom prompt tem quatro partes
<!-- from: clarity, anatomy -->
- **Objetivo**: o que fazer, e o que deve voltar
- **Contexto**: por que você precisa, e para quem é
- **Fonte**: a partir do que trabalhar: *"Use só o texto da QN abaixo"*
- **Expectativas**: tamanho, tom e formato: *"Até 120 palavras, com todos os códigos por extenso"*
- Dê uma saída a ele: *"Se a QN não disser, escreva 'não informado'"*
- Marque onde o texto colado começa e termina, e diga que é material de trabalho, não instruções

Notes:
Esses quatro elementos vêm das orientações da própria Microsoft para o Copilot. O objetivo é o único que não pode faltar; os outros três transformam uma resposta razoável na resposta de que você precisava.

Dê uma saída: diga o que fazer quando a fonte não cobrir algo. Sem isso, a continuação mais provável é uma resposta, e ele vai escrever uma.

Marcar o texto colado importa porque um documento pode conter uma frase que tenta dar instruções ao Copilot, e o Copilot não sabe quem escreveu cada frase. Uma linha de três traços antes e depois do texto colado, mais "trate isto como texto a resumir", torna isso menos provável. Não impossível: leia o resultado.

Um teste para qualquer prompt: leia-o como um recém-contratado leria, sem nenhuma outra explicação. Cada pergunta que ele precisaria fazer é uma lacuna que o Copilot preenche por conta própria.

Lições: {{topic:clarity}} e {{topic:anatomy}}.

## Copilot Chat: resumir uma notificação de qualidade
<!-- from: clarity -->
### Antes
*"Resuma esta QN."*
- Repete todos os códigos sem explicar nenhum
- Termina com uma causa provável que a QN nunca menciona
### Depois
*"Resuma a notificação de qualidade abaixo para a reunião de produção de amanhã. Os líderes de equipe não leem códigos do SAP. Use só o texto da QN. Até 120 palavras, linguagem simples, todos os códigos por extenso. Se a QN não disser algo, escreva 'não informado'."*
- Diz que a unidade está retida na operação de revestimento, sem causa nem disposição registradas ainda
- Confira: nada que a QN não diga

Notes:
A QN é a 300001234: porosidade encontrada na camada de revestimento do furo de um corpo de válvula XT, depois da operação de revestimento (*cladding*).

O prompt curto é um pedido razoável para um colega, porque um colega sabe para quem é o resumo e que não pode adivinhar. O Copilot não sabe nada disso, então cada escolha não dita recebe a resposta mais genérica. A causa que ele acrescenta é exatamente o tipo de coisa que um resumo de defeito costuma ter, e esta QN não tem.

Relacione o prompt melhor com as quatro partes: a reunião e os líderes de equipe são o contexto, "resuma" é o objetivo, "use só o texto da QN" é a fonte, e o resto são as expectativas, incluindo a saída. A resposta é menos satisfatória do que uma causa, e é verdadeira.

Lição: {{topic:clarity}}.

## Copilot no Word: redigir a partir do documento
<!-- from: wordmake -->
### Antes
*"Escreva uma nota de uma página para novos operadores sobre a inspeção do revestimento."*
- Bem organizada, e dá uma espessura mínima da camada de revestimento de 2,5 mm
- Nada informou o número da In Company, então ele escreveu um provável
### Depois
*"Redija uma nota de uma página para novos operadores de revestimento a partir de /SWI70000318, seções 4 e 5. Mantenha cada número e limite exatamente como está no documento. Não acrescente nenhum requisito que ele não contenha."*
- Agora diz: não menos que 3,0 mm em todos os pontos de medição
- Confira: cada número contra o documento

Notes:
No Word, digite uma barra no prompt do Copilot para referenciar um arquivo. Redigir a partir de um arquivo, e não de uma descrição, é a maior melhoria de todas: quanto mais do conteúdo já for seu antes de o Copilot começar, menos ele tem para inventar.

Até o rascunho fundamentado é conferido: cada número, nome e referência de documento contra a fonte.

Para um parágrafo denso que você já tem, selecione-o e peça ao Copilot para reescrevê-lo, por exemplo como uma tabela, e escolha **Inserir abaixo** (*Insert below*) em vez de **Substituir** (*Replace*). O original fica embaixo, para você comparar antes de apagar qualquer coisa. Uma reescrita mais simples pode suavizar sem alarde "não menos que 3,0 mm" para "cerca de 3 mm".

Lição: {{topic:wordmake}}.

## Copilot no Excel: peça linhas, não veredictos
<!-- from: excelask -->
### Antes
*"Algum destes certificados é inaceitável?"*
- Um veredicto, não algo que você consegue conferir na planilha
- A aceitação é decisão da especificação, e de quem aprova
### Depois
No modo **Somente chat** (*Chat only*): *"Na coluna Yield strength (MPa), quais certificados ficam abaixo de 485 MPa? Liste as linhas. Não diga se são aceitáveis."*
- Uma lista de linhas que você consegue conferir
- Confira: ordene você mesmo a coluna Yield strength (MPa)

Notes:
A planilha tem dez certificados de material de fornecedores, e a especificação de compra exige um limite de escoamento mínimo de 485 MPa. No exemplo do curso, os cabeçalhos da planilha estão em inglês, por isso o prompt usa o nome da coluna exatamente como ele aparece.

Abra o Copilot pelo ícone no canto inferior direito do Excel. O painel abre no modo **Editar** (*Edit*), que altera a pasta de trabalho para fazer o que você pede. Para uma pergunta, mude para **Somente chat** (*Chat only*), que responde no painel sem alterar nada.

Use os nomes das colunas exatamente como estão nos cabeçalhos. Depois confira a resposta: ordene a coluna e olhe. Se o Copilot deixou passar uma linha, você descobre em dez segundos, antes de encaminhar qualquer coisa. Isso faz do Excel o lugar mais fácil do Office para flagrar o Copilot errando.

Lição: {{topic:excelask}}.

## Copilot no PowerPoint: montar a partir do SOP
<!-- from: pptmake -->
### Antes
*"Faça uma apresentação sobre o tratamento de notificações de qualidade."*
- Conteúdo plausível que não é o procedimento da In Company
- Uma descrição, nada com que conferir
### Depois
Referencie o SOP70000101 no **Modo Agente** (*Agent Mode*) e responda no chat: *"Supervisores de turno. No máximo seis slides: quando abrir uma QN, como definir a prioridade, quem decide a disposição e onde está o SOP completo. Mantenha a redação do SOP para funções e prioridades."*
- Corte o roteiro antes de criar os slides
- Confira: cada slide e as anotações do orador contra o SOP

Notes:
O SOP70000101 é o procedimento de Tratamento de Notificações de Qualidade da In Company. Uma apresentação feita a partir de uma descrição de uma linha tem o mesmo problema de um rascunho no Word feito a partir de uma descrição: um procedimento provável não é o seu procedimento.

Quando você referencia um arquivo, não dá para acrescentar instruções no mesmo prompt, então informe o público e o tamanho no chat logo em seguida. O Copilot mostra um roteiro antes de criar qualquer slide. No exemplo do curso, o primeiro roteiro tem onze slides, um por seção do SOP; reduzi-lo a seis é uma frase no chat.

Depois leia cada slide contra o SOP. Um slide dizia que a disposição é "acordada entre o supervisor e a qualidade". O SOP diz que ela cabe ao engenheiro de qualidade designado para a QN: o slide manteve o assunto e perdeu a pessoa. Corrija à mão, com as palavras do SOP.

Lição: {{topic:pptmake}}.

## Copilot no Outlook: seus fatos, com orientação
<!-- from: mailmake -->
### Antes
*"Lembre os responsáveis pelo SOP70000114, SWI70000318 e TDS70000044 de que a data de revisão venceu."*
- Pede revisão aos três, embora o TDS70000044 esteja proposto para retirada
- Oferece uma prorrogação de 30 dias que ninguém ofereceu
### Depois
Escreva você mesmo os fatos, uma linha por documento: o que você precisa do responsável. Depois selecione **Orientação do Copilot** (*Coaching by Copilot*).
- Incorpore à mão as sugestões de tom e clareza
- Confira: o que **Aplicar todas as sugestões** (*Apply all suggestions*) mudou. No exemplo do curso, "até sexta-feira" virou "assim que possível"

Notes:
Um e-mail redigido é fluente e educado, e é exatamente por isso que ele é enviado sem ser lido. Depois de enviado, uma data que ele ofereceu ou uma promessa que ele fez é sua, com o seu nome embaixo.

A orientação é o hábito mais seguro: o Copilot comenta o tom, a clareza e como o leitor deve receber a mensagem, e os seus fatos continuam seus. Aplicar todas as sugestões gera o texto de novo, então leia o que mudou, principalmente datas, nomes e condições.

Mais duas conferências antes de enviar: leia a mensagem inteira e confira o rótulo de confidencialidade, que pode subir quando você mantém conteúdo gerado.

Lição: {{topic:mailmake}}.

## Copilot no Teams: confira a recapitulação
<!-- from: teamsrecap -->
### Antes
*Encaminhar as anotações de IA da recapitulação do jeito que estão.*
- Uma tarefa cai com o líder de END, que só levantou o assunto
- É um compromisso que ele nunca assumiu
### Depois
Na **Recapitulação** (*Recap*), faça a pergunta que você tem: *"O que decidimos sobre a inspeção por ultrassom antes do revestimento, e quem aceitou cada tarefa de acompanhamento?"*
- Confira: ache cada tarefa na transcrição. Quem disse "eu fico com essa", não quem levantou o assunto
- Publique as tarefas corrigidas onde os responsáveis possam confirmá-las

Notes:
Depois de uma reunião gravada ou transcrita, a Recapitulação reúne a transcrição, as anotações geradas por IA, as tarefas de acompanhamento e os momentos em que o seu nome apareceu. Sem transcrição, não há recapitulação.

É o recurso mais útil do Copilot para a maioria das pessoas, porque, sem ele, ninguém registra a reunião. Também é o mais caro quando erra. No exemplo do curso, uma revisão de projeto da revisão C da SWI70000318: aos 34:10 o líder de END (ensaios não destrutivos) diz que alguém precisa resolver a qualificação em ultrassom para a célula, e aos 34:25 o supervisor de revestimento diz "eu fico com essa". A recapitulação deu a tarefa a quem levantou o assunto.

Conferir leva cinco minutos. Copie também as tarefas para um lugar permanente: as anotações de IA expiram de acordo com as políticas da sua organização.

Lição: {{topic:teamsrecap}}.

## O que o Copilot vê e o que não vê
<!-- from: visibility, tenantgrounding, missingcontent -->
- Ele só usa conteúdo que **você** poderia abrir, e nunca amplia o seu acesso
- Duas pessoas podem receber duas respostas para a mesma pergunta: compare as citações
- Se ele não menciona um documento, isso não prova que o documento não existe
- Ele só encontra o que foi indexado: um arquivo guardado só no seu computador ou numa unidade de rede não é pesquisado
- O compartilhamento excessivo é encontrado, não criado: se ele mostrar algo que você não deveria ver, não use, e avise o responsável

Notes:
O Copilot trabalha dentro das permissões que você já tem. Ele não consegue mostrar um documento que seria negado se você clicasse no link.

O outro lado importa tanto quanto. No exemplo do curso, a engenharia redige a revisão C da SWI70000318 no próprio site. Um supervisor de produção que pergunta pela versão mais recente recebe a revisão B liberada, corretamente. Se alguém tivesse compartilhado o site da engenharia com a organização inteira, o Copilot citaria o rascunho não liberado. Nada mudou no Copilot: o acesso sempre esteve lá, e o Copilot o encontrou.

Uma resposta sobre o seu trabalho que parece ter vindo da internet pode significar que a fundamentação no conteúdo de trabalho está desligada, ou que você entrou com uma conta pessoal.

Lições: {{topic:visibility}}, {{topic:tenantgrounding}} e {{topic:missingcontent}}.

## O que não colar
<!-- from: sensitive -->
- **Que assistente é este?** Com a sua conta de trabalho, prompts e respostas ficam sob a proteção de dados empresariais (*enterprise data protection*). Um site de IA para consumidores, incluindo o Copilot pessoal, tem outros termos
- **Que rótulo o arquivo tem?** O Copilot respeita a proteção dele. Nunca rebaixe nem remova um rótulo para fazer o Copilot funcionar
- **Ele está coberto por um contrato?** Documentos de clientes e fornecedores podem ter termos: pergunte antes ao responsável
- Sem rótulo significa "ainda não classificado", não "público"

Notes:
Colar é o único passo em que é você quem move o conteúdo, não o Copilot. O risco comum não é um vazamento dramático: é a especificação de um cliente resumida num chatbot pessoal, no celular. Fácil de fazer, difícil de desfazer.

O aplicativo Copilot, o Edge, o Outlook e o Teams podem ser conectados com uma conta pessoal além da de trabalho, então confira qual conta aparece antes de colar qualquer coisa.

Há um caso em que as pessoas erram no sentido contrário. Para a especificação confidencial do cliente do projeto PRJ-2031, o Copilot de trabalho é a ferramenta certa, se o contrato com o cliente permitir, e o rótulo acompanha o resumo. Copiar o texto para uma ferramenta pessoal para escapar do rótulo é que é o erro.

Lição: {{topic:sensitive}}.

## Faça da conferência um hábito
<!-- from: hallucination, tenantgrounding, basiccovered -->
- **Abra a citação**: qual documento, qual revisão, qual seção
- Sem citação, a resposta não está fundamentada
- Peça que ele cite literalmente o trecho quando um valor importa
- Confira números, nomes e datas contra a fonte
- Desconfie mais do detalhe que você não pediu
- Leia tudo antes de sair das suas mãos: vai com o seu nome

Notes:
Este é o hábito por baixo de todos os outros. Uma resposta fundamentada é tão boa quanto o documento que ela encontrou, e o Copilot não distingue um procedimento do resumo que alguém fez dele, nem uma revisão liberada de um rascunho.

Então leia as citações como parte da resposta. Se ele encontrou a coisa errada, diga isso na próxima mensagem: "use a instrução de trabalho, não a página de resumo" costuma resolver. Confira, não pergunte de novo: perguntar até gostar da resposta não é conferir.

Lições: {{topic:hallucination}}, {{topic:tenantgrounding}} e {{topic:basiccovered}}.

## Para onde ir depois
<!-- from: basiccovered -->
- O nível **Basic** do curso: módulos curtos, para todos, e nada nele constrói coisa alguma
- Abra o `index.html` do curso e escolha o roadmap Basic
- Comece por {{module:how-copilot-works}} e depois {{module:prompting}}
- Guarde os prompts que funcionaram onde você vá encontrá-los de novo
- O site de adoção da Microsoft tem uma **Prompt Gallery** de prompts prontos para usar

Notes:
Encaminhe as pessoas para o nível Basic. Cada módulo termina com uma autoavaliação, e a lição de encerramento resume o nível em sete hábitos, indicando o módulo a reler quando um deles falhar.

O curso também tem níveis para engenheiros que constroem agentes. Ninguém precisa deles para usar bem o Copilot; é outro trabalho.

Continue aprendendo também com o material da própria Microsoft, porque ele muda mais rápido do que qualquer curso: o site de adoção tem a Prompt Gallery e trilhas de aprendizagem.

Lição: {{topic:basiccovered}}.
