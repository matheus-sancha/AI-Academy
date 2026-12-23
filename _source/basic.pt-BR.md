---
subtitle: Mapa do curso Basic
tagline: Para todos na empresa — o que é o Copilot, como escrever prompts para ele e como usá-lo bem no Chat e nos aplicativos do Office.
next_label: Quer criar agentes? Comece pelo Intermediate
audience: Todos
card: O que é um LLM e por que ele inventa coisas, a técnica de escrever prompts, o que o Copilot consegue e não consegue ver no seu tenant, o Microsoft Copilot Chat, o Copilot no Word, Excel, PowerPoint, Outlook e Teams, e como usar agentes que outras pessoas criaram.
source: b6e68dc1
---

# how-copilot-works | Como o Copilot funciona
As três ideias que explicam tudo o que o Copilot faz bem e tudo o que ele erra.

## llm | O que é um LLM
Um modelo de linguagem grande (LLM) é uma rede neural treinada com enormes quantidades de texto para prever o próximo token de uma sequência. Prevendo o próximo token repetidas vezes, ele consegue responder perguntas, resumir, escrever código e seguir instruções. A saída depende da entrada e de alguma aleatoriedade, por isso o mesmo prompt pode dar respostas diferentes.
- doc | LLM fundamentals (trilha de aprendizado do Microsoft Agent Framework) | https://learn.microsoft.com/en-us/agent-framework/journey/llm-fundamentals
- doc | How generative AI and LLMs work (documentação de IA do .NET) | https://learn.microsoft.com/en-us/dotnet/ai/conceptual/how-genai-and-llms-work
- video | Introduction to AI concepts (AI-901) | https://www.youtube.com/watch?v=-MkEEXFODZU

## context | Contexto e janela de contexto
O contexto é tudo o que o modelo vê em uma solicitação: instruções, histórico da conversa, conteúdo recuperado e a sua própria mensagem. A janela de contexto é o número máximo de tokens que cabe nela, contando entrada e saída. Quando a janela enche, parte do conteúdo tem de ser descartada ou resumida, e a qualidade pode cair antes de você chegar ao limite.
- doc | Understanding tokens (documentação de IA do .NET) | https://learn.microsoft.com/en-us/dotnet/ai/conceptual/understanding-tokens
- doc | Prompt engineering techniques (Microsoft Foundry) | https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering

## hallucination | Alucinações e fundamentação
LLMs podem dar respostas confiantes e fluentes que estão erradas ("alucinações"), porque geram texto plausível, não fatos verificados. A fundamentação é a principal correção: o modelo recebe conteúdo confiável para responder a partir dele e é instruído a citá-lo. É por isso que uma resposta do Copilot com citações que você pode abrir vale mais do que uma resposta fluente sem elas.
- doc | Groundedness detection (Azure AI Content Safety) | https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/groundedness
- doc | Retrieval-augmented generation (documentação de IA do .NET) | https://learn.microsoft.com/en-us/dotnet/ai/conceptual/rag

# prompting | Como escrever prompts
Escrever pedidos que recebem respostas previsíveis: a única habilidade que compensa em todas as ferramentas deste curso.

## anatomy | Anatomia de um prompt
Um prompt costuma ter três camadas. As instruções permanentes definem quem o assistente é e quais são as regras dele. O contexto é o conteúdo que ele deve usar. A sua mensagem é o pedido em si. Manter essas camadas separadas deixa um prompt mais fácil de corrigir quando dá errado, e torna mais difícil que instruções escondidas em um documento assumam o controle.
- doc | System message design | https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/advanced-prompt-engineering
- course | Understanding prompt engineering fundamentals (Generative AI for Beginners) | https://learn.microsoft.com/en-us/shows/generative-ai-for-beginners/understanding-prompt-engineering-fundamentals-generative-ai-for-beginners

## clarity | Clareza e especificidade
Prompts vagos recebem respostas vagas. Diga o papel, a tarefa, o público, as restrições (tamanho, tom, o que não fazer) e como é um bom resultado. A orientação da Microsoft: seja específico e deixe o mínimo possível para interpretação.
- doc | Prompt engineering techniques (Microsoft Foundry) | https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering
- course | Write effective prompts (treinamento do Microsoft Learn) | https://learn.microsoft.com/en-us/training/modules/write-effective-prompts-do-more-prompting/
- video | Better prompts = better AI (Microsoft Learn) | https://www.youtube.com/watch?v=k4geocw07nc

## fewshot | Exemplos few-shot
Mostrar ao modelo um ou mais exemplos de entrada → saída ("few-shot") costuma funcionar melhor do que descrever o formato em palavras. Mantenha os exemplos curtos, realistas e coerentes com a saída que você quer.
- doc | Prompt engineering techniques — few-shot learning | https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering
- doc | Prompt engineering concepts (.NET) | https://learn.microsoft.com/en-us/dotnet/ai/conceptual/prompt-engineering-dotnet

## output | Formatos de saída
Diga exatamente como você quer a resposta: uma lista com marcadores, uma tabela com colunas nomeadas, um resumo de um parágrafo, um e-mail pronto para enviar. Pedir um formato é o jeito mais barato de deixar uma resposta utilizável sem editá-la, e deixa uma resposta errada mais fácil de perceber: uma coluna que falta chama a atenção de um jeito que uma frase que falta não chama.
- doc | Prompt engineering techniques — specify output structure | https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering
- course | Write effective prompts (treinamento do Microsoft Learn) | https://learn.microsoft.com/en-us/training/modules/write-effective-prompts-do-more-prompting/

## decompose | Dividindo tarefas
Os modelos se saem melhor quando uma tarefa complexa é dividida em etapas ordenadas: primeiro extrair os fatos, depois compará-los, depois escrever o resumo. Peça uma etapa de cada vez e confira cada resultado antes de seguir, em vez de fazer uma pergunta longa e torcer para dar certo.
- doc | Prompt engineering techniques — break the task down | https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering

## iterate | Iterando nos prompts
Escrever prompts é experimental: escreva um prompt, teste-o em alguns casos realistas, compare as respostas e refine. A maior parte do ganho vem da segunda e da terceira tentativa, não da primeira. Guarde os prompts que funcionaram em algum lugar onde você consiga encontrá-los de novo: as suas próprias anotações, ou uma página que a sua equipe compartilha.
- doc | Prompt engineering techniques (Microsoft Foundry) | https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering
- course | Write effective prompts to achieve optimal results (treinamento do Microsoft Learn) | https://learn.microsoft.com/en-us/training/modules/write-effective-prompts-do-more-prompting/

# how-copilot-sees-your-work | Como o Copilot vê o seu trabalho
O que o Copilot consegue alcançar dentro da empresa, o que não consegue e o que você nunca deve entregar a ele. Tudo nos cinco módulos de aplicativos que vêm a seguir se apoia neste.

## tenantgrounding | Fundamentado no seu próprio trabalho
O Copilot consegue responder a partir do conteúdo da sua própria organização (documentos, e-mails, chats e reuniões), não só do que o modelo aprendeu no treinamento. É isso que o torna útil no trabalho, e também o que faz os erros dele serem específicos da sua empresa, e não genéricos.
- doc | What is Microsoft Copilot? | https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-overview
- doc | How does Microsoft Copilot work? | https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-architecture
- doc | Semantic indexing for Microsoft Copilot | https://learn.microsoft.com/en-us/microsoftsearch/semantic-index-for-copilot

## visibility | Você só vê o que já poderia abrir
O Copilot trabalha dentro das permissões que você já tem. Ele não consegue mostrar um documento que seria negado a você se você mesmo clicasse no link, e usá-lo não amplia o seu acesso. O outro lado importa tanto quanto: conteúdo compartilhado em excesso fica muito mais fácil de encontrar, então o Copilot traz à tona erros de compartilhamento que sempre estiveram lá.
- doc | Data, Privacy, and Security for Microsoft Copilot | https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy
- doc | How Copilot Chat works in Microsoft 365 apps | https://support.microsoft.com/en-us/microsoft-365-copilot/how-copilot-chat-works-in-microsoft-365-apps

## missingcontent | Por que o Copilot não encontrou um arquivo
Uma resposta que deixa de fora o documento óbvio é a reclamação mais comum, e raramente a culpa é do modelo. As causas habituais são permissões, o lugar onde o arquivo está, um formato que nunca foi indexado e conteúdo novo demais. Conhecer essa lista curta transforma "o Copilot não serve para nada" em uma pergunta que você consegue de fato responder.
- doc | How does Microsoft Copilot work? | https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-architecture
- doc | Semantic indexing for Microsoft Copilot | https://learn.microsoft.com/en-us/microsoftsearch/semantic-index-for-copilot

## sensitive | O que não colar
Nem todo assistente que se chama "Copilot" é o mesmo assistente, e nem todos tratam o seu conteúdo do mesmo jeito. Saiba em qual você está, o que os rótulos de confidencialidade da sua organização significam para um arquivo que você está prestes a resumir, e trate tudo o que está coberto por um contrato com cliente ou fornecedor como algo a conferir antes de compartilhar, e não depois.
- doc | Data, Privacy, and Security for Microsoft Copilot | https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy
- doc | Learn about sensitivity labels (Microsoft Purview) | https://learn.microsoft.com/en-us/purview/sensitivity-labels
- doc | Microsoft Purview data security and compliance protections for Microsoft 365 Copilot and other generative AI apps | https://learn.microsoft.com/en-us/purview/ai-microsoft-purview

## rai | Princípios de IA Responsável
Os seis princípios de IA Responsável da Microsoft são imparcialidade, confiabilidade e segurança, privacidade e segurança, inclusão, transparência e responsabilidade. Use-os como uma lista de verificação sobre o seu próprio uso do Copilot: quem é afetado por esta resposta, e como alguém saberia se ela estivesse errada?
- doc | Responsible AI Principles and Approach | https://www.microsoft.com/en-us/ai/principles-and-approach
- video | Responsible AI Principles (AI-3017 Ep. 3) | https://www.youtube.com/watch?v=8Ra5L1aQ5YM

# copilot-chat | Microsoft Copilot Chat
O assistente que não fica dentro de nenhum documento específico — aonde você vai quando a pergunta envolve toda a sua semana de trabalho.

## m365chat | Microsoft Copilot Chat
O Microsoft Copilot Chat é o assistente do dia a dia que você encontra no Teams, no Outlook, nos aplicativos do Office e no navegador. Ele fundamenta as respostas no seu conteúdo de trabalho e na web. É o lugar certo para perguntas que não são sobre um arquivo aberto: descobrir qual documento cobre um procedimento, ou reunir o que aconteceu em um trabalho.
- doc | Microsoft Copilot hub | https://learn.microsoft.com/en-us/microsoft-365/copilot/
- video | Explore Microsoft 365 Copilot Chat (MS-4023) | https://www.youtube.com/watch?v=jdwx6ztuJpE
- course | Write effective prompts to achieve optimal results (treinamento do Microsoft Learn) | https://learn.microsoft.com/en-us/training/modules/write-effective-prompts-do-more-prompting/

# copilot-in-word | Copilot no Word
Ler, redigir e reescrever documentos longos — o aplicativo em que os resumos do Copilot mais valem a pena.

## wordask | Perguntando sobre o documento que você tem aberto
O Copilot no Word consegue responder perguntas sobre o documento à sua frente: o que ele cobre, onde um requisito específico está escrito, o que uma seção pede de você. Faça perguntas estreitas e leia a resposta comparando com o texto, porque uma paráfrase confiante de um procedimento não é o mesmo que o procedimento.
- doc | Create a summary of your document with Copilot in Word | https://support.microsoft.com/en-us/word/copilot/create-a-summary-of-your-document-with-copilot-in-word
- doc | Welcome to Copilot in Word | https://support.microsoft.com/en-us/word/welcome-to-copilot-in-word

## wordmake | Redigindo e reescrevendo
As duas coisas que o Copilot no Word mais faz são começar um rascunho a partir de uma descrição e reformular um trecho que você já tem: mais curto, mais simples, em outro tom ou como tabela. Redigir a partir de uma descrição é a mais fraca das duas, porque nada limita o que ele escreve; reformular um texto que você forneceu é a mais forte, porque o conteúdo já é seu.
- doc | Draft and add content with Copilot in Word | https://support.microsoft.com/en-us/word/copilot/draft-and-add-content-with-copilot-in-word
- doc | Edit content and rewrite with Copilot in Word | https://support.microsoft.com/en-us/word/edit-with-copilot-in-word

## wordtemplate | Começando por um modelo controlado
Documentos controlados têm uma estrutura obrigatória, e um rascunho que a ignora custa mais para corrigir do que economizou. Comece pelo modelo, mantenha os títulos dele e use o Copilot para preencher seções, e não para inventar a forma. O que ele produzir ainda passa pela mesma revisão que qualquer coisa que você mesmo digitou.
- doc | Create a file from a template with the Microsoft Copilot app | https://support.microsoft.com/en-us/microsoft-365-copilot/create-a-file-from-a-template-with-the-microsoft-365-copilot-app
- doc | Draft and add content with Copilot in Word — reuse format and structure | https://support.microsoft.com/en-us/word/copilot/draft-and-add-content-with-copilot-in-word

## wordlimits | Onde o Copilot no Word deixa a desejar
Documentos longos, idiomas que não o inglês e significado carregado pela formatação são onde os resultados ficam fracos, e os motivos são específicos, não misteriosos: há um limite para quanto de um documento chega ao modelo de uma vez, e formatação não é conteúdo. Como ele trata alterações controladas, comentários e objetos incorporados não está documentado. Conte com conferir você mesmo a estrutura e os números.
- doc | Frequently asked questions about Copilot in Word | https://support.microsoft.com/en-us/office/frequently-asked-questions-about-copilot-in-word-7fa03043-130f-40f3-9e8b-4356328ee072
- doc | Data, Privacy, and Security for Microsoft Copilot | https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy

# copilot-in-excel | Copilot no Excel
Ler e dar forma a dados em tabela — o aplicativo com o resultado mais fácil de conferir, e o que altera o seu arquivo por padrão.

## excelask | Perguntando sobre uma tabela
O Copilot no Excel responde perguntas sobre os dados à frente dele: o que as colunas significam, quais linhas se destacam, como um grupo se compara com outro. Como a resposta é sobre dados que você consegue ver, este é o lugar mais fácil do Office para pegar o Copilot errando: o número bate com a planilha ou não bate.
- doc | Get started with Copilot in Excel | https://support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel
- doc | Get data insights with Copilot in Excel | https://support.microsoft.com/en-us/excel/copilot/data-insights-with-copilot-in-excel

## excelmake | Montando uma tabela a partir de documentos
Uma tarefa comum é transformar uma pilha de documentos (certificados, relatórios, formulários) em uma tabela que você consegue ordenar e filtrar. Decida as colunas antes de começar, acerte algumas linhas à mão e use-as como padrão. As colunas que você escolheu são o que torna o resultado conferível depois.
- doc | Copilot in Excel data sources | https://support.microsoft.com/en-us/excel/copilot/copilot-in-excel-data-sources
- doc | Overview of Excel tables | https://support.microsoft.com/en-us/office/overview-of-excel-tables-7ab0bb7d-3a9e-4b56-a3c9-6c94334e492c

## excelformula | As fórmulas que ele escreve, e como conferi-las
O Copilot explica uma fórmula que você não entende e propõe uma para um resultado que você descreve, e essa é a coisa mais útil que ele faz no Excel. As duas precisam ser conferidas: leia a fórmula comparando com o que você pediu e teste-a em linhas cuja resposta você já sabe. Uma fórmula que erra sempre na mesma direção parece certa em um gráfico.
- doc | Turn Copilot formula suggestions on or off in Excel | https://support.microsoft.com/en-us/excel/copilot/copilot-formula-suggestions-turn-on-off
- doc | Overview of formulas in Excel | https://support.microsoft.com/en-us/office/overview-of-formulas-in-excel-ecfdc708-9162-49e8-b993-c311f47ca173
- doc | Get data insights with Copilot in Excel | https://support.microsoft.com/en-us/excel/copilot/data-insights-with-copilot-in-excel

## excellimits | Onde o Copilot no Excel deixa a desejar
O Copilot no Excel altera a pasta de trabalho por padrão, e em um arquivo compartilhado todo mundo vê a alteração. A Microsoft diz que ele pode cometer erros e não deve ser usado para decisões sensíveis, e ele não edita uma pasta de trabalho com cálculo manual nem uma que esteja com check-out no SharePoint. Como ele lida com células mescladas, linhas em branco e números armazenados como texto não está documentado, então arrume a planilha antes: um trabalho que você teria de fazer de qualquer jeito.
- doc | Frequently asked questions about Copilot in Excel | https://support.microsoft.com/en-us/excel/copilot/frequently-asked-questions-about-copilot-in-excel
- doc | Get started with Copilot in Excel | https://support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel
- doc | Overview of Excel tables | https://support.microsoft.com/en-us/office/overview-of-excel-tables-7ab0bb7d-3a9e-4b56-a3c9-6c94334e492c

# copilot-in-powerpoint | Copilot no PowerPoint
Transformar algo que você já escreveu em algo que dá para apresentar — e decidir o que isso deve dizer.

## pptask | Perguntando sobre uma apresentação
O Copilot no PowerPoint consegue resumir uma apresentação que alguém enviou a você e responder perguntas sobre o que há nela, o que é mais rápido do que clicar por cinquenta slides para achar o único número que você foi buscar.
- doc | Frequently asked questions about Copilot in PowerPoint | https://support.microsoft.com/en-us/office/frequently-asked-questions-about-copilot-in-powerpoint-3e229188-9086-4f4c-9f9f-824cd25ae84f
- doc | Create a new presentation with Copilot in PowerPoint | https://support.microsoft.com/en-us/powerpoint/copilot/create-a-new-presentation-with-copilot-in-powerpoint

## pptmake | Transformando um documento em apresentação
O melhor uso do Copilot no PowerPoint é montar um primeiro rascunho a partir de um documento que você já tem, e não de uma descrição de uma linha: o documento de origem limita o conteúdo, então há muito menos para inventar. Conte com cortar slides: um rascunho de apresentação é generoso com eles.
- doc | Create a new presentation with Copilot in PowerPoint | https://support.microsoft.com/en-us/powerpoint/copilot/create-a-new-presentation-with-copilot-in-powerpoint
- doc | Copilot tutorial: Create a branded presentation from a file | https://support.microsoft.com/en-us/powerpoint/copilot-tutorial-create-a-branded-presentation-from-a-file

## pptbrand | Modelos e temas: o que se mantém
Uma apresentação gerada herda a aparência do modelo de onde partiu: os slides de exemplo, os espaços reservados, as cores do tema e as fontes do tema, mas não formatações avulsas. Comece pelo modelo ou pelo kit de marca da sua organização e depois confira o que a geração não resolve: texto que transborda da caixa, imagens de banco ou geradas, e layouts que não combinam com o conteúdo.
- doc | Keep your presentation on-brand with Copilot | https://support.microsoft.com/en-us/powerpoint/copilot/keep-your-presentation-on-brand-with-copilot
- doc | Copilot tutorial: Create a branded presentation from a file | https://support.microsoft.com/en-us/powerpoint/copilot-tutorial-create-a-branded-presentation-from-a-file

## pptlimits | Onde o Copilot no PowerPoint deixa a desejar
Slides gerados tendem a ser prolixos, com peso igual e fracos no único ponto que você de fato precisava passar. O Copilot não sabe qual slide importa, nada confere um slide contra outro, e as ferramentas de reescrita dele trabalham em caixas de texto inteiras e pulam formas. Trate o resultado como um rascunho a enxugar, nunca como uma apresentação pronta para apresentar.
- doc | Frequently asked questions about Copilot in PowerPoint | https://support.microsoft.com/en-us/office/frequently-asked-questions-about-copilot-in-powerpoint-3e229188-9086-4f4c-9f9f-824cd25ae84f
- doc | Keep your presentation on-brand with Copilot | https://support.microsoft.com/en-us/powerpoint/copilot/keep-your-presentation-on-brand-with-copilot

# copilot-in-outlook | Copilot no Outlook
O e-mail é onde a maioria das pessoas conhece o Copilot, e onde um rascunho ruim causa mais estrago.

## mailask | Resumindo uma conversa
Uma longa conversa com responder a todos é o caso mais claro para um resumo: você quer a decisão e as perguntas em aberto, não quarenta mensagens. Leia o resumo atrás do que você precisa (o que foi decidido, o que ainda está em aberto, quem deve o quê), abra a mensagem que cada ponto cita e confira a conclusão com as últimas mensagens, que é onde as conversas mudam de rumo.
- doc | Summarize an email thread with Copilot in Outlook | https://support.microsoft.com/en-us/office/summarize-an-email-thread-with-copilot-in-outlook-a79873f2-396b-46dc-b852-7fe5947ab640
- doc | Welcome to Copilot in Outlook | https://support.microsoft.com/en-us/outlook/welcome-to-copilot-in-outlook

## mailmake | Redigindo uma resposta e recebendo orientação
O Copilot consegue redigir uma resposta a partir de algumas palavras sobre o que você quer dizer, e também revisar um rascunho que você escreveu e comentar o tom, a clareza e o tamanho. O segundo é o hábito mais seguro: ele mantém a sua intenção e os seus fatos, e só muda a forma como eles chegam a quem lê.
- doc | Draft an email message with Copilot in Outlook | https://support.microsoft.com/en-us/office/draft-an-email-message-with-copilot-in-outlook-3eb1d053-89b8-491c-8a6e-746015238d9b
- doc | Get email coaching with Copilot in Outlook | https://support.microsoft.com/en-us/office/get-email-coaching-with-copilot-in-outlook-91a3cd56-1586-4a31-85c7-2eb8cdb02405

## mailtriage | Colocando a caixa de entrada em dia
Depois de um tempo fora, a pergunta útil não é "resuma meus e-mails", e sim "o que depende de mim". O Copilot consegue marcar os e-mails que chegam com prioridade alta, normal ou baixa, favorecendo os que esperam por você, e você pode ensinar a ele o que importa, mas só para os e-mails que chegarem depois que você ligar o recurso. As marcas dele são um ponto de partida para a triagem, não uma decisão: nada sabe quais das suas conversas de fato importam.
- doc | Prioritize my inbox with Copilot in Outlook | https://support.microsoft.com/en-us/outlook/copilot-outlook/prioritize-my-inbox
- doc | Welcome to Copilot in Outlook | https://support.microsoft.com/en-us/outlook/welcome-to-copilot-in-outlook

## maillimits | Onde o Copilot no Outlook deixa a desejar
O e-mail tem duas armadilhas específicas. Um resumo achata a conversa, então uma ressalva que alguém fez uma vez e todos ignoraram pode sumir; e uma resposta redigida é fluente o bastante para ser enviada sem ler, e é assim que um compromisso errado sai da empresa com o seu nome. O Copilot também só trabalha na sua própria caixa de correio: caixas compartilhadas, delegadas, de grupo e de arquivo morto, e alguns e-mails criptografados, estão fora do alcance dele.
- doc | Frequently asked questions about Copilot in Outlook | https://support.microsoft.com/en-us/office/frequently-asked-questions-about-copilot-in-outlook-07420c70-099e-4552-8522-7d426712917b
- doc | Data, Privacy, and Security for Microsoft Copilot | https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy

# copilot-in-teams | Copilot no Teams
Reuniões e chats. O único módulo de aplicativo em que o que o Copilot consegue fazer depende de uma configuração que outra pessoa controla.

## teamsask | Colocando em dia um chat ou canal
O Copilot no Teams consegue dizer a que ponto chegou um chat longo ou uma conversa de canal, que é o caminho mais rápido de volta a uma conversa que andou enquanto você estava em outro lugar. Pergunte o que foi decidido e o que está sem solução, e abra as mensagens que ele aponta antes de agir com base nelas. Por padrão, ele lê só os últimos 30 dias, e não consegue ler arquivos compartilhados na conversa.
- doc | How to use Microsoft Copilot in Teams chats and channels | https://support.microsoft.com/en-us/office/use-copilot-in-microsoft-teams-chat-and-channels-cccccca2-9dc8-49a9-ab76-b1a8ee21486c
- doc | Frequently asked questions about Copilot in Microsoft Teams | https://support.microsoft.com/en-us/office/frequently-asked-questions-about-copilot-in-microsoft-teams-e8737767-4087-4ae6-b1d8-10264152b05a

## teamsmake | Redigindo mensagens e anotações
Na caixa de redação, o Copilot reformula uma mensagem que você já digitou: reescreve, deixa mais curta ou mais longa, muda o tom ou traduz. Os seus fatos vêm primeiro, que é o hábito seguro do e-mail já embutido. O que resta conferir é o que a reescrita mudou, porque um ajuste de tom pode transformar uma esperança em uma promessa.
- doc | Rewrite and adjust your messages with Copilot in Microsoft Teams | https://support.microsoft.com/en-us/office/rewrite-and-adjust-your-messages-with-copilot-in-microsoft-teams-53315d9c-93be-45ab-9004-2f8205725cc7
- doc | Frequently asked questions about Copilot in Microsoft Teams | https://support.microsoft.com/en-us/office/frequently-asked-questions-about-copilot-in-microsoft-teams-e8737767-4087-4ae6-b1d8-10264152b05a

## teamsrecap | Recapitulação da reunião e itens de ação
A recapitulação de uma reunião traz o que foi discutido, o que foi decidido e quem concordou em fazer o quê. É a coisa de maior valor que o Copilot faz para a maioria das pessoas, porque a alternativa é ninguém anotar. Também é a de maior custo quando está errada: um item de ação atribuído à pessoa errada é um compromisso que ela nunca assumiu.
- doc | Recap in Microsoft Teams | https://support.microsoft.com/en-us/teams/meetings/recap-in-microsoft-teams
- doc | Catch up on meetings with Microsoft Copilot in Teams | https://support.microsoft.com/en-us/teams/copilot/catch-up-on-meetings-with-microsoft-365-copilot-in-teams

## teamslimits | Onde o Copilot no Teams deixa a desejar
O Copilot pode ser usado durante uma reunião sem que ela seja transcrita ou gravada, mas perguntar a ele sobre a reunião **depois** exige que a transcrição ao vivo tenha estado ligada: uma escolha que o organizador faz dentro de uma política que a sua organização define, então a mesma pessoa tem resultados diferentes em duas reuniões no mesmo dia. Reuniões hospedadas fora da sua organização estão fora do alcance, e uma recapitulação herda tudo o que a transcrição errou.
- doc | Catch up on meetings with Microsoft Copilot in Teams | https://support.microsoft.com/en-us/teams/copilot/catch-up-on-meetings-with-microsoft-365-copilot-in-teams
- doc | Start, stop, and download live transcripts in Microsoft Teams meetings | https://support.microsoft.com/en-us/teams/meetings/start-stop-and-download-live-transcripts-in-microsoft-teams-meetings

# using-agents-others-built | Usando agentes que outras pessoas criaram
Os agentes que seus colegas publicam aparecem nas ferramentas que você já usa, e são avaliados do mesmo jeito que qualquer outra resposta.

## usingagents | Usando agentes que alguém publicou
Um agente publicado aparece onde você já trabalha (no Teams, no Microsoft Copilot, em um site) e costuma ser criado para uma única tarefa, com um conjunto específico de documentos por trás. Trate-o exatamente como você trataria o Copilot: leia o que ele cita, perceba quando uma pergunta sai daquilo para que ele foi criado e avise quem o publicou quando uma resposta estiver errada. Você é a única pessoa que pode fazer isso.
- doc | Connect and configure an agent for Teams and Microsoft Copilot | https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams
- doc | Compare declarative and custom engine agents | https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview

# finishing-basic | Concluindo o nível Basic
O que este nível preparou você para fazer e o que não preparou, e para onde ir se você quiser construir.

## basiccovered | O que você já consegue fazer
Você sabe por que o Copilot inventa coisas, como pedir o que você de fato quer, o que ele consegue e não consegue ver dentro da empresa, e como usá-lo no Chat e nos cinco aplicativos do Office sem aceitar a palavra dele para nada. Isso é todo este nível, e para a maioria das pessoas é tudo de que elas precisam. Ele não prepara você para criar um agente: é para isso que serve o Intermediate, e é uma porta que você pode deixar fechada.
- doc | Microsoft Copilot hub | https://learn.microsoft.com/en-us/microsoft-365/copilot/
- doc | Accelerate your Microsoft Copilot adoption (Microsoft Adoption) | https://adoption.microsoft.com/en-us/copilot/
