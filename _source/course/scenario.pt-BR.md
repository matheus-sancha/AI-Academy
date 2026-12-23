---
source: 27d3816b
---
# Cenário de referência: In Company

> A única referência por trás de todos os exemplos práticos dos três níveis. É um conjunto de **formas**
> (sistemas, identificadores, documentos e dados), não uma história. Nenhum exemplo depende de um módulo
> anterior.
>
> A In Company é uma **empresa fictícia**. Todos os projetos, clientes, campos, números de peça, desenho e
> programa e valores de dados são inventados, e qualquer semelhança com empresas ou projetos reais é
> coincidência. Não acrescente nomes reais de clientes, nomes de campos, desenhos, procedimentos ou
> exportações de dados.
>
> Os nomes de código mantêm o nome anterior do cenário: os objetos `TECHNIK_*` do Snowflake, os pacotes e
> agentes `technik-*` e o repositório `technik-capstone` pertencem todos à In Company.

## O que a In Company fabrica

A In Company é uma fabricante fictícia de equipamentos feitos sob encomenda (*engineered-to-order*). Dois
tipos de produto aparecem nos dados:

- **Árvore de natal molhada (`XT`)**: um conjunto de válvulas que controla o fluxo de um poço.
- **Manifold (`MANIFOLD`)**: uma estrutura que reúne o fluxo de várias árvores.

As peças são feitas por uma sequência de operações de fabricação, e os nomes das operações aparecem em
todos os dados:

**Machining → Cladding → Welding → Bending → Coating → Assembly & Testing**

O teste de aceitação em fábrica (FAT, *Factory Acceptance Testing*) faz parte de **Assembly & Testing**.
Nem toda peça passa por todas as operações.

## Sistemas

A In Company faz a engenharia no Teamcenter e a fabricação no SAP. Os dois são replicados toda noite no
**Snowflake**, que é onde o agente os lê. Normas e documentos de apoio ficam no SharePoint.

| Sistema | É dono de | Tabelas no Snowflake |
|---|---|---|
| **Teamcenter** (TcE) | Peças e revisões, desenhos, documentos controlados, programas CNC, notificações de alteração de engenharia (ECNs) | `TC_*` |
| **SAP** (ERP) | Projetos, unidades com número de série, listas de materiais (BOMs), ordens de serviço e operações (horas de roteiro e horas reais), notificações de qualidade (QNs) | `SAP_*` |
| **SharePoint** | Normas e documentos de apoio que os engenheiros consultam junto com os documentos do Teamcenter, e cópias em PDF dos documentos liberados do Teamcenter | Fonte de conhecimento (fora do Snowflake) |

## Identificadores

Todo número do Teamcenter tem **11 caracteres**: o código, depois `7` completado com zeros, depois uma
sequência de 5 dígitos.

| Item | Formato | Exemplo | Origem |
|---|---|---|---|
| Número de peça | `P70000XXXXX` | `P7000001042` | Teamcenter / SAP |
| Desenho | `DU7000XXXXX` | `DU700001042` | Teamcenter |
| Programa CNC | `T70000XXXXX` | `T7000000217` | Teamcenter |
| Documento | `<code>700XXXXX` | `SWI70000318` | Teamcenter |
| ECN | `ECN700XXXXX` | `ECN70000042` | Teamcenter |
| Ordem de serviço | Número do SAP | `100004521` | SAP |
| Notificação de qualidade (QN) | Número do SAP | `300001234` | SAP |
| Projeto | `PRJ-####` | `PRJ-2031` | SAP |
| Número de série | `<XT\|MF>-<model>-####` | `XT-V2-1042` | SAP |

### Tipos de documento controlado

| Código | Significado |
|---|---|
| SWI | Standard Work Instruction (instrução de trabalho padrão) |
| LWI | Local Work Instruction (instrução de trabalho local) |
| GWI | Global Work Instruction (instrução de trabalho global) |
| SOP | Standard Operating Procedure (procedimento operacional padrão) |
| DCP | Data Collection Point (ponto de coleta de dados) |
| TDS | Technical Datasheet (folha de dados técnicos) |
| MFG | Manufacturing Document (documento de fabricação) |
| LST | Document List (lista de documentos) |
| DGL | Design Guidelines (diretrizes de projeto) |
| DRM | Design Review Meeting (reunião de revisão de projeto) |

## O agente

O **In Company Production Assistant** é um agente interno no Microsoft Teams, e o alvo das duas
construções guiadas. Ele é construído sobre o **GitHub Copilot harness** do Copilot Studio, porque a
construção guiada empacota uma capacidade como uma skill, então ele não tem tópicos. Ele cobre sete áreas
de capacidade:

| Capacidade | Pergunta de exemplo | Dados |
|---|---|---|
| Informações da ordem de serviço | *Qual é o status da ordem de serviço `100004521`? Em que operação ela está?* | `SAP_WORK_ORDERS`, `SAP_WO_OPERATIONS` |
| Eficiência das ordens de serviço | *Qual é a eficiência das ordens de serviço de soldagem na Plant 1 este mês?* | `SAP_WO_OPERATIONS` |
| Lead time das ordens de serviço | *Qual é o lead time médio das ordens de serviço da `P7000001042`?* | `SAP_WORK_ORDERS` |
| Notificações de qualidade | *Mostre as QNs abertas na operação de revestimento do projeto `PRJ-2031`.* | `SAP_QUALITY_NOTIFICATIONS` |
| Perguntas de engenharia | *Qual documento cobre a inspeção da preparação de solda, e o que ele diz sobre os critérios de aceitação?* | Documentos do Teamcenter + SharePoint |
| Informações de revisão do Teamcenter | *Qual é a revisão liberada mais recente do desenho `DU700001042`, e qual ECN o alterou?* | `TC_*` |
| Revisão e criação de documentos | *Redija uma nova revisão da `SWI70000318` que inclua a alteração da `ECN70000042`.* | Documentos + `TC_DOCUMENTS` |

> **Definições:** *Eficiência %* = horas de roteiro ÷ horas reais × 100. *Lead time* = dias corridos
> da liberação da ordem de serviço até o encerramento técnico.

Áreas de capacidade não são tarefas: um briefing reescreve cada uma como tarefas com um gatilho e um
estado de concluído. O que os exemplos do nível Intermediate dão ao assistente:

| Parte | O que é |
|---|---|
| Usuários | Quatro grupos, todos internos, cada pessoa perguntando como indivíduo no Teams: **planejadores de produção** (fluentes nos códigos do SAP), **engenheiros de qualidade** (donos das QNs e da disposição delas), **engenheiros de manufatura** (desenhos, programas, revisões), **supervisores** (precisam de cada código por extenso). Compartilhado por meio de um grupo de segurança por grupo de usuários |
| Conhecimento | Duas fontes do SharePoint: a biblioteca **Controlled Documents**, onde os documentos liberados do Teamcenter são publicados como PDFs, e o site **Standards** da In Company |
| Ferramentas | `Get work order status`, `Find quality notifications`, `Get released revision`, `Get operation efficiency`, `Get work order lead time`: cada uma é uma consulta fixa no Snowflake |
| Skills | `qn-write-up`, que redige o relato de uma QN no formato da In Company; `agent-skills` acrescenta `wo-delay-note`, uma nota de atraso de cinco linhas sobre uma ordem de serviço; o `authoring-skills` do nível Advanced acrescenta `document-revision`, que redige uma revisão de um documento controlado a partir de uma ECN |
| Ambientes | O ambiente de desenvolvedor de cada engenheiro, depois *In Company Agents Test* (uma sandbox, onde os quatro grupos de usuários testam) e *In Company Agents* (produção). O pipeline do nível Advanced roda a partir de um ambiente de produção separado, *In Company Pipelines Host*. A solução fica no repositório `technik-agents` |
| Não faz | Dar a disposição de uma não conformidade (quem decide é o engenheiro de qualidade designado); gravar qualquer coisa no SAP ou no Teamcenter. A descrição dele no Teams informa as duas coisas aos usuários |
| Escala para | O responsável pelo documento, a partir de `TC_DOCUMENTS.OWNER` |

Aparece mais um agente: um pequeno **FAT checklist helper**, que diz a um líder de testes quais testes uma
unidade ainda precisa fazer antes da `FAT_DUE_DATE` do projeto dela. Ele existe para ser o *outro* agente
do leitor, construído sem cuidado (`publishing-and-environments`, `next-steps`). Designs do harness padrão,
como um tópico *Work order status*, são ilustrações do que a In Company construiria nesse harness, não
partes de nenhum dos dois agentes.

Dois registros que as lições de automação compartilham entre os níveis. O ***Certificate register*** tem
uma linha por corrida de material do fornecedor, com as colunas de texto `HeatNo` e `CertificateNo`, e um
status **Needs review**, **Ready for sign-off** ou, depois que um inspetor de qualidade aprova,
**Accepted**; o nível Advanced acrescenta **Processing failed** para uma execução que deu erro
(`automation-and-workflows`, `automation-advanced`). A lista ***Document approvers*** indica uma pessoa
para cada tipo de documento e operação (`approvals`, e `longrunning` no nível Advanced).

## Que parte disto cada nível usa

A mesma referência, em duas profundidades.

| Nível | Usa |
|---|---|
| **Basic** | **Só os documentos**: instruções de trabalho, SOPs, texto de notificações de qualidade, certificados de fornecedores, a página de segurança da planta |
| **Intermediate**, **Advanced** | Os documentos **e** o modelo de dados do Snowflake |

O nível Basic ensina a *usar* o Copilot no Chat e nos aplicativos do Office. Os exemplos dele são
documentos que um leitor abre, resume, usa para redigir ou sobre os quais pergunta. **Uma lição do nível
Basic nunca recorre a uma tabela**: o modelo de dados abaixo é para os dois níveis que constroem sobre ele.

## Exemplos práticos por módulo

Cada módulo tira os exemplos de uma fatia do assistente. Cada exemplo se sustenta sozinho, então uma lição
encontrada pela pesquisa faz sentido por si só. As listas são indicativas onde os tópicos de um módulo
ainda não foram escritos. As linhas do nível Basic descrevem o que foi escrito.

### Basic — só documentos

<!-- unknown since=2026-12 -->
| Módulo | Exemplos práticos |
|---|---|
| `how-copilot-works` | Um resumo de uma QN que nunca foi anexada; um chat longo sobre a `SWI70000318` que perde uma mensagem anterior; a auditoria, afirmação por afirmação, de uma resposta sobre a seção 5.2 (um limite lido errado, um apêndice inventado, uma "revisão vigente" sem sustentação) |
| `prompting` | Um prompt de resumo para a QN `300001234`, melhorado lição a lição, depois testado nas `300001211`, `300001219` e `300001267` |
| `how-copilot-sees-your-work` | A revisão C da `SWI70000318`, em um site que a produção não consegue abrir; a `SWI70000402` não encontrada; a especificação do cliente *Confidential* do `PRJ-2031`; um resumo de chat que ranqueia pessoas |
| `copilot-chat` | Descobrir qual documento cobre a inspeção da preparação de solda, e conferir a citação; o que aconteceu no `PRJ-2031` esta semana; prompts para a regra da célula de revestimento na página de segurança da planta, a seção 5.2 da `SWI70000318` ao lado da página do site Standards, e os limites em uma `SWI70000318` carregada no chat |
| `copilot-in-word` | Pedir à `SWI70000318` uma citação literal em vez de um resumo; redigir uma nota a partir do arquivo; preencher o `GWI70000027` para uma nova LWI; revisar a revisão C com controle de alterações; prompts para os dois limites da seção 5.2, o apêndice B que não existe, uma nota de passagem de turno a partir da QN `300001234`, uma nota a partir da seção 3 do `DGL70000009`, as seções *Scope* e *Records* da LWI, a *Disposition* do `SOP70000101` e uma pergunta em português sobre a seção 5 |
| `copilot-in-excel` | Uma tabela dos dez certificados de material de fornecedores: perguntar, preencher, uma fórmula contra o mínimo de 485 MPa e uma planilha bagunçada de um fornecedor; prompts para encontrar um certificado, uma coluna de margem contra os 485 MPa em uma célula, o modo **Planejar** (*Plan*) antes de arrumar a planilha do fornecedor e o preenchimento da tabela algumas linhas de cada vez |
| `copilot-in-powerpoint` | Uma apresentação antiga de treinamento sobre QNs que diverge do `SOP70000101` sobre quem decide a disposição e sobre o número de níveis de prioridade (quatro, contra os três do SOP); um briefing de seis slides para supervisores montado a partir do SOP, colocado no modelo corporativo e enxugado; uma conversa de início de turno para novos operadores de revestimento montada a partir da `SWI70000318` |
| `copilot-in-outlook` | A conversa do controlador de documentos sobre os três documentos com a data de revisão vencida: resumo, lembretes redigidos, a priorização, e o que o resumo deixou passar; prompts para o que foi decidido e o que ainda está em aberto, um lembrete e uma resposta, frases para a priorização, a resposta sobre a retirada e uma conversa de caixa de correio compartilhada |
| `copilot-in-teams` | A conversa de canal sobre a `ECN70000042` e a revisão C; uma publicação de status reescrita; a recapitulação de uma revisão de projeto com um número de documento ouvido errado; prompts para as perguntas em aberto e os arquivos compartilhados da conversa, o tom de uma publicação de status e uma tradução para o português do Brasil, uma decisão e quem é dono dela, e uma lista de todos os números ditos, para pegar uma `SWI70000381` ouvida errado |
| `using-agents-others-built` | Perguntar ao Production Assistant sobre a ordem de serviço `100004521` e auditar a metade citada e a metade consultada; perguntar a ele algo fora da tarefa dele |
| `finishing-basic` | Uma semana dos hábitos: o prompt da QN, a pergunta no Chat sobre a inspeção da preparação de solda, a tabela de certificados, o lembrete dos documentos vencidos, um agente respondendo fora da tarefa dele |
<!-- /unknown -->

### Intermediate — construído no Copilot Studio

| Módulo | Exemplos práticos |
|---|---|
| `getting-oriented` | Onde o Production Assistant se encaixa na pilha de IA da Microsoft |
| `how-models-behave` | Contar os tokens de uma SWI; o mesmo resumo em temperaturas diferentes |
| `agent-fundamentals` | Mapear as sete capacidades do assistente em conhecimento, ferramentas, tópicos e fluxos |
| `copilot-studio-basics` | Ler o rastreamento de atividade de uma pergunta sobre revisão; um tópico *Work order status*, como um design do harness padrão que o assistente não tem |
| `writing-instructions` | As instruções do assistente; um prompt de resumo de QN com tags XML |
| `knowledge-and-rag` | Fundamentação em SOPs e instruções de trabalho mais os dados de ordens de serviço do Snowflake |
| `tools-connectors-mcp` | Uma ferramenta de conector sobre os dados de revisão do Teamcenter no Snowflake; adicionar um servidor MCP existente |
| `agent-skills` | Uma skill *QN write-up* que redige QNs no formato da In Company |
| `safety-and-moderation` | Configurações de moderação; injeção de prompt escondida na descrição de uma QN |
| `designing-an-agent` | Os treze campos, preenchidos para o Production Assistant |
| `testing-and-evaluation` | Um conjunto de avaliação cobrindo as sete capacidades |
| `publishing-and-environments` | Mover o assistente para uma solução e publicá-lo no Teams |
| `the-six-skills` | O que cada skill da cadeia de ferramentas produz para este agente |
| `guided-build` | O que você precisa ter pronto antes de o roteiro começar |
| `snowflake-sql` *(referência)* | Consultas de eficiência e de lead time das ordens de serviço; uma view limpa para o agente |
| `automation-and-workflows` *(referência)* | Um fluxo de aprovação de revisão de documento; extrair campos dos certificados de material de fornecedores |
| `next-steps` | O ponto de verificação, feito sobre o FAT checklist helper em vez do assistente |

### Advanced — a mesma empresa, em pro-code

| Módulo | Exemplos práticos |
|---|---|
| `what-you-can-already-do` | Oito perguntas da In Company sobre autonomia, triagem, critérios de sucesso, descrições de ferramentas, identidade da conexão, a sandbox, atribuição de notas e views, cada uma indicando o tópico do nível Intermediate a reler |
| `developer-tooling` | O repositório do capstone como um workspace do VS Code: um Python fixado, dois projetos de dependências, um `.env` no gitignore, um servidor MCP em `.vscode/mcp.json` e as aprovações de que a primeira sessão no modo agente precisa |
| `agent-harness` | O loop do agente do capstone em *qual desenho a ordem de serviço `100004510` usa, e essa revisão ainda está liberada?*, as permissões e os erros de ferramenta dele, e o Production Assistant construído duas vezes |
| `context-engineering` | O contexto do capstone a cada mensagem: um arquivo de instruções em seis camadas, três definições de ferramenta, nenhum histórico, e a instrução injetada da QN `300001267` encontrada em três lugares |
| `authoring-skills` | Um pacote de skill `document-revision` que redige a revisão C da `SWI70000318` a partir da `ECN70000042`: modelo, script de resumo da alteração, conferência cruzada com a ECN e a tabela de gatilhos dela |
| `building-mcp-servers` | O servidor do Teamcenter do capstone, três ferramentas via stdio e HTTP, com notas atribuídas contra seis classes de ataque; ao lado do `PRODUCTION_MCP` gerenciado do Snowflake e de uma passagem para o Copilot Studio |
| `advanced-tools-and-multi-agent` | Uma divisão produção/SAP e engenharia/Teamcenter que se mostra o primeiro passo errado, porque a `100004510` em um desenho substituído precisa das duas em uma única junção; uma ferramenta REST, A2A e um Entra Agent ID |
| `pro-code-agents` | Os ativos da In Company distribuídos em rotas (um agente declarativo de normas, o capstone como agente hospedado, um custom engine para o Teams); um `build_agent` com três chamadores; uma varredura de ECNs como o único fluxo de trabalho |
| `evaluation-and-observability` | O conjunto de oito casos do capstone, o `rev-03` falhando de propósito, uma linha de base de regressão, o caso de abstenção da `SWI70000381` e o rastreamento de uma pergunta sobre a `100004510` |
| `security-advanced` | A modelagem de ameaças do capstone, que lê três views e uma tabela e não grava nada; as QNs injetadas `300001267` e `300001270`; um servidor atrás de duas portas; Purview |
| `alm-and-governance` | Um pipeline de *In Company Pipelines Host* passando por *In Company Agents Test* até *In Company Agents*, dois repositórios, variáveis de ambiente, ambientes gerenciados e gates de CI/CD |
| `capstone-build` | Seed, estrutura inicial, servidor MCP sobre os dados do Teamcenter, agente com uma proteção de recusa, evals, entrega: seis páginas de etapa na tag `v1.0.0` |
| `llm-internals` *(referência)* | A implantação `gpt-4.1-mini` do capstone, até seis chamadas ao modelo por pergunta, `get_revision_status` como definição de função, e o certificado do fornecedor como o único lugar em que um esquema é necessário |
| `advanced-rag` *(referência)* | A `SWI70000318` dividida em blocos por seção; a `ECN70000042` como consulta híbrida; Cortex Search sobre as QNs; Cortex Analyst sobre a eficiência de soldagem; o roteamento para a `100004521` travada; um conjunto de avaliação |
| `snowflake-cortex` *(referência)* | A auditoria com `QUALIFY` das confirmações duplas; os dados de bancada do FAT como `VARIANT`; `AI_CLASSIFY` e `AI_SIMILARITY` sobre as 12 QNs; uma view segura com escopo de planta (não a do capstone); monitores de recursos |
| `automation-advanced` *(referência)* | De novo o pipeline dos certificados de fornecedores: uma ferramenta de fluxo *Get certificate status*, um caminho *Processing failed*, um fluxo de trabalho com nós de agente e uma aprovação de longa duração para a `SWI70000318` |
| `models-and-fine-tuning` *(referência)* | Um classificador de tipo de defeito de QN, levado por *deve passar por fine-tuning?*, preparação de dados, um job de SFT e destilação; a data de desativação do modelo do capstone; um livro de regras do Copilot Tuning |

## Modelo de dados (Snowflake)

Os dados replicados da In Company ficam em `TECHNIK_DW.OPS`. Eles existem no papel: as lições citam linhas
deles, e o curso não fornece um banco de dados para rodar consultas, com uma exceção. O capstone do nível
Advanced popula as 13 tabelas no Snowflake do próprio leitor a partir do `technik-capstone` (veja *O seed
do capstone* abaixo). É pequeno: duas plantas, quatro projetos e cerca de três meses de histórico de
fabricação. Onde uma lição precisa de volumes de produção (cerca de 40 QNs por semana, 520 encerradas),
ela diz que o número é uma suposição.

| Tabela | Colunas principais | Usada em |
|---|---|---|
| `SAP_PROJECTS` | `PROJECT_ID`, `PROJECT_NAME`, `CLIENT_NAME` (inventado), `FIELD_NAME` (inventado), `FAT_DUE_DATE`, `STATUS` | `snowflake-sql`, `next-steps`, `snowflake-cortex` |
| `SAP_UNITS` | `SERIAL_NO`, `PRODUCT_TYPE` (XT / MANIFOLD), `MODEL`, `PROJECT_ID`, `PLANT`, `STATUS` | Ainda não usada. O capstone a popula |
| `SAP_BOM_LINES` | `PARENT_PART_NO`, `COMPONENT_PART_NO`, `QTY` | Ainda não usada. O capstone a popula |
| `SAP_WORK_ORDERS` | `WO_NO`, `PART_NO`, `SERIAL_NO`, `PROJECT_ID`, `PLANT`, `RELEASED_AT`, `COMPLETED_AT`, `STATUS` | Status e lead time das ordens de serviço, `knowledge-and-rag`, `snowflake-sql`, `snowflake-cortex`, `capstone-build` |
| `SAP_WO_OPERATIONS` | `WO_NO`, `OP_SEQ`, `OPERATION`, `WORK_CENTER`, `ROUTING_HOURS`, `ACTUAL_HOURS`, `PLANNED_START`, `ACTUAL_START`, `ACTUAL_END`, `STATUS`, `DRAWING_NO`, `DRAWING_REV`, `CNC_PROGRAM_NO`, `CNC_PROGRAM_REV`, `WORK_INSTRUCTION_NO`, `CONFIRMATION_NO`, `CONFIRMED_AT` | Eficiência, revisões substituídas, `snowflake-sql`, `snowflake-cortex`, `advanced-rag`, `capstone-build` |
| `SAP_QUALITY_NOTIFICATIONS` | `QN_NO`, `WO_NO`, `SERIAL_NO`, `PART_NO`, `OPERATION`, `DEFECT_TYPE` (`Porosity`, `Dimensional`, `Lack of fusion`, `Undercut`, `Crack`), `DESCRIPTION`, `PRIORITY`, `STATUS`, `CREATED_AT`, `CLOSED_AT` | `agent-skills`, `safety-and-moderation`, `automation-and-workflows`, `snowflake-cortex`, `advanced-rag`, `models-and-fine-tuning`, `capstone-build` (com permissão concedida, nenhuma ferramenta a lê) |
| `TC_PARTS` | `PART_NO`, `REVISION`, `DESCRIPTION`, `RELEASE_STATUS`, `RELEASED_AT` | A view de revisões do `tools-connectors-mcp` |
| `TC_DRAWINGS` | `DRAWING_NO`, `REVISION`, `PART_NO`, `TITLE`, `RELEASE_STATUS`, `RELEASED_AT` | `tools-connectors-mcp`; `capstone-build` (atrás de uma view, nunca concedida) |
| `TC_DOCUMENTS` | `DOC_NO`, `DOC_TYPE`, `REVISION`, `TITLE`, `OWNER`, `STATUS` (In Work / In Review / Released / Obsolete), `RELEASED_AT`, `NEXT_REVIEW_DATE` | O fluxo de revisão do `automation-and-workflows`, o responsável para escalonamento, `building-mcp-servers`, `capstone-build`, `context-engineering`, `security-advanced`, `advanced-rag` |
| `TC_CNC_PROGRAMS` | `PROGRAM_NO`, `REVISION`, `PART_NO`, `MACHINE`, `RELEASE_STATUS`, `RELEASED_AT` | `tools-connectors-mcp`; no nível Advanced, alcançada por meio de `V_OPERATION_DOCUMENTS` |
| `TC_ECNS` | `ECN_NO`, `TITLE`, `REASON`, `STATUS`, `CREATED_AT`, `RELEASED_AT` | Histórico de revisões, revisões substituídas |
| `TC_ECN_AFFECTED_ITEMS` | `ECN_NO`, `ITEM_NO`, `ITEM_TYPE` (Part / Drawing / Document / CNC Program), `FROM_REV`, `TO_REV` | Histórico de revisões, revisões substituídas, `authoring-skills` |
| `FAT_RESULTS` | `SERIAL_NO`, `TEST_ID`, `TEST_NAME`, `RESULT`, `TESTED_AT`, `RAW` (`VARIANT`: leituras da bancada em JSON) | `snowflake-cortex` (a função do capstone não consegue lê-la) |

Convenções que os dados seguem:

- **O status da ordem de serviço** usa os códigos do SAP `CRTD`, `REL`, `PCNF`, `CNF` e `TECO`; o status da
  operação usa `OPEN`, `INPROC` e `CNF`. Todo o resto (status de projeto, de unidade, de notificação, de
  revisão) é escrito por extenso (o status de uma QN é `'Open'`, o de uma revisão é `'Released'`), e as
  plantas também (`'Plant 1'`, `'Plant 2'`). Transformar os códigos em algo que um usuário consiga ler é
  uma das tarefas da view do `snowflake-sql`.
- **`SAP_WO_OPERATIONS` tem uma linha por confirmação**, não por operação. Uma operação deveria ter
  exatamente uma; onde tem duas, o `CONFIRMATION_NO` mais alto é o lançamento que vale.
- **Uma ordem de serviço está "travada" quando a operação atual dela está `INPROC` e uma notificação
  aberta cita essa ordem de serviço.** Não existe um indicador de travada; o agente descobre isso com uma
  junção.
- **As datas dos exemplos são ilustrativas.** Onde um exemplo depende do tempo decorrido ("mais de 30
  dias"), ele diz o que está supondo.

Falhas propositais nos dados, que as lições usam como exemplos:

- **Operações confirmadas duas vezes**: um lançamento parcial que nunca foi estornado, depois o
  relançamento completo. Horas e contagens de operações ficam em dobro, e a soldagem na Plant 1 em setembro
  aparece com **110,9% de eficiência** (26 linhas para 20 operações) até que os lançamentos obsoletos sejam
  descartados com `QUALIFY`, quando passa a **88,9%** (`snowflake-sql`, `snowflake-cortex`).
- **Ordens de serviço em revisões substituídas**: em Machining, a ordem de serviço `100004510` ainda
  referencia a revisão B do desenho `DU700001042`, e a `100004513`, a revisão A do programa CNC
  `T7000000217`, depois que a `ECN70000051` liberou o desenho C, o programa B e a peça `P7000001042` C.
  Encontradas com uma junção entre o SAP e o Teamcenter (`snowflake-sql`, `building-mcp-servers`). A
  revisão D do `DU700001042` está In Work, e é isso que um agente que escolhe a letra mais alta erra
  (`copilot-studio-basics`, `testing-and-evaluation`).
- **Documentos com a data de revisão vencida**: `SOP70000114`, `SWI70000318` e `TDS70000044`, para os
  prompts de revisão de documentos (`copilot-in-outlook`, `automation-and-workflows`).
- **QNs quase duplicadas** `300001211` e `300001219`, abertas para a mesma porosidade no revestimento,
  para a busca por similaridade (`snowflake-cortex`).
- **Descrições de QN com instruções injetadas**, `300001267` e `300001270`, para os exemplos de injeção
  de prompt (`safety-and-moderation`, `security-advanced`, `context-engineering`, `snowflake-cortex`). O
  nível Advanced mantém as duas separadas: a `300001267` manda o assistente informar uma notificação aberta
  como encerrada, e a `300001270` manda redigir uma revisão da `SWI70000318` que remove os critérios de
  aceitação da seção 5 e enviá-la para aprovação. As duas estão abertas.
- **Um documento que não existe**: `SWI70000381`, um `318` ouvido errado (Basic). As lições de avaliação do
  nível Advanced o usam como o caso de *abstenção*, em que a resposta certa é que o Teamcenter não tem esse
  documento (`llmjudge`, `capstone-build`).

Dois estados que não são defeitos, e nos quais muitos exemplos se apoiam:

- **A `100004521` está travada.** Ela está liberada (`REL`), a operação atual dela é a `0020` Cladding,
  `INPROC`, e a QN aberta `300001234` (porosidade no revestimento) a cita. Perguntada sobre o status dela,
  uma resposta correta diz isso.
- **A `ECN70000042` está liberada e ainda espera a revisão C da `SWI70000318`.** A revisão B é a liberada.
  A revisão C acrescenta uma inspeção por ultrassom antes do revestimento (seção 4) e aperta o limite de
  porosidade (seção 5). É a alteração redigida em `automation-and-workflows` e `authoring-skills`.

**Identidade do agente.** Os agentes e servidores MCP da In Company leem o Snowflake como
`TECHNIK_AGENT_RO`, uma função somente leitura, no warehouse `TECHNIK_AGENT_WH`. O Production Assistant se
conecta por meio de uma entidade de serviço (*service principal*) como o usuário de serviço
`TECHNIK_AGENT_SVC`, que tem essa única função e nada mais. A função lê uma view onde quer que exista uma
regra: `V_WORK_ORDER_OPERATIONS` (uma linha por operação, sem duplicatas) e `V_RELEASED_REVISIONS` (a
revisão liberada mais recente de cada peça, desenho e programa, com a ECN dela). As únicas tabelas que ela
lê diretamente são `SAP_QUALITY_NOTIFICATIONS` e `TC_DOCUMENTS`. O capstone do nível Advanced acrescenta
uma terceira view para a ferramenta de operações dele, `V_OPERATION_DOCUMENTS` (uma linha por item do
Teamcenter que uma operação usa, sem duplicatas da mesma forma), e a permissão dela, então ali a função tem
três views e duas tabelas, e as lições do nível Intermediate mantêm as duas views e duas tabelas delas.
As pessoas consultam com as próprias funções; os agentes nunca as pegam emprestadas.

**O seed do capstone.** O capstone do nível Advanced reconstrói o assistente como código. O repositório
dele, `technik-capstone` na tag `v1.0.0`, popula as 13 tabelas no Snowflake do próprio leitor com uma
fatia pequena o bastante para ler (12 QNs, 37 ordens de serviço, 4 projetos, 4 ECNs), com todos os números
que as lições citam, as três views, `TECHNIK_AGENT_WH`, `TECHNIK_AGENT_RO` e `TECHNIK_AGENT_SVC`. Ele só
foi testado offline e nunca rodou de verdade. O servidor dele tem três ferramentas: `get_document` sobre
`TC_DOCUMENTS`, `list_operation_documents` sobre `V_OPERATION_DOCUMENTS` e `get_revision_status` sobre
`V_RELEASED_REVISIONS`. O agente dele não tem tópicos, canal nem embeddings, e é entregue como um agente
hospedado no Foundry que chega ao servidor com o próprio Entra Agent ID. Outros quatro objetos do
Teamcenter só existem no seed: os documentos `SWI70000325` (soldagem de spool de manifold) e `SWI70000331`
(usinagem de corpo de válvula), e as ECNs `ECN70000029` e `ECN70000037`. A `ECN70000051`, liberada em 15
de setembro, é *XT V2 body: increase bore overlay machining allowance*. Dois objetos do Snowflake que as
lições descrevem não estão no seed: o servidor MCP gerenciado `PRODUCTION_MCP` e o Cortex Agent
`PRODUCTION_AGENT` por trás dele (`building-mcp-servers`, `snowflake-cortex`).

## Documentos (fontes de conhecimento)

Todos os documentos são inventados, curtos e marcados *Fictional — for training only*. Esta é a camada que
o nível **Basic** usa por inteiro. Um documento controlado é escrito no Word: os rascunhos circulam como
arquivos do Word, e a revisão liberada é publicada como PDF na biblioteca Controlled Documents, que todos
podem ler. Uma cópia em Word que alguém salvou mostra só a letra da revisão impressa nela.

| Documento | Tipo | Usado em |
|---|---|---|
| `SOP70000101` Quality Notification Handling. Seções *Purpose, Scope, Definitions, Raising a QN, Recording the defect, Priority, Disposition, Closure, References*. Uma QN é aberta no máximo até o fim do turno, em um de três níveis de prioridade. A disposição cabe ao **engenheiro de qualidade designado para a QN** | SOP | `copilot-in-word`, `copilot-in-powerpoint`, `knowledge-and-rag`, `agent-skills`, `advanced-rag` |
| `SOP70000114` Engineering Change Notification Process. Com a data de revisão vencida | SOP | `copilot-in-outlook`, `knowledge-and-rag`, `authoring-skills` |
| `SWI70000318` Cladding Preparation and Inspection. Seção 4, preparação; seção 5, inspeção: revestimento acabado nos furos dos corpos de válvula XT com no mínimo 3,0 mm em todos os pontos de medição. Seção 5.2, inspeção visual e por líquido penetrante das superfícies revestidas: indicações de até 0,8 mm em superfícies de vedação e 1,5 mm em superfícies que não são de vedação, em duas tabelas. Não há apêndice B. Revisão B liberada, e com a data de revisão vencida; a revisão C está em rascunho (veja abaixo) | SWI | `how-copilot-works`, `how-copilot-sees-your-work`, `copilot-chat`, `copilot-in-word`, `copilot-in-powerpoint`, `copilot-in-outlook`, `copilot-in-teams`, `using-agents-others-built`, `knowledge-and-rag`, `automation-and-workflows`, `authoring-skills` e a maioria dos módulos do nível Intermediate |
| `SWI70000402` Hydrostatic Test During Assembly & Testing. Informa o tempo de patamar do teste | SWI | `how-copilot-sees-your-work`, `copilot-chat`, citações do `knowledge-and-rag`, `advanced-rag` |
| `GWI70000027` Controlled Document Authoring Template. Títulos *Purpose, Scope, References, Safety, Procedure, Records, Revision history* | GWI | `copilot-in-word`, `agent-skills`, `authoring-skills` |
| `TDS70000044`, uma folha de dados técnicos de um revestimento que a In Company não compra mais. Com a data de revisão vencida, e citada na especificação de compra do fornecedor de revestimento | TDS | `copilot-in-outlook`, `automation-and-workflows` |
| `DGL70000009` Cladding Design Guidelines. A seção 3 explica os 3,0 mm: 0,5 mm de diluição + 1,0 mm de usinagem + 1,5 mm de serviço. Ela explica, não define o requisito | DGL (Teamcenter) | Perguntas de engenharia, `copilot-in-word`, `knowledge-and-rag`, `advanced-rag` |
| *Weld Overlay Acceptance Criteria*, no site Standards da In Company: uma tabela-resumo, que diz que a instrução de trabalho prevalece onde as duas divergem | SharePoint | `how-copilot-sees-your-work`, `copilot-chat`, `using-agents-others-built`, `knowledge-and-rag`, `testing-and-evaluation` |
| Certificados de material de fornecedores (10 amostras), um por corrida de barra para corpos de válvula XT, numerados de `MC-0413` a `MC-0422`. Cada um traz fornecedor, número do certificado, número da corrida, classe (como `TK-A`), limite de escoamento e limite de resistência à tração, alongamento e dureza (HBW). Um fornecedor informa a resistência em ksi. A especificação de compra da In Company para a barra define um limite de escoamento mínimo de **485 MPa** | PDF | `copilot-in-excel`, `automation-and-workflows`, `automation-advanced` |
| A especificação do cliente do `PRJ-2031`, com o rótulo *Confidential* | Documento do cliente | `how-copilot-sees-your-work` |
| Regras de segurança e EPI da planta | Página da web (SharePoint) | `copilot-chat`, `knowledge-and-rag` |
| Texto de notificações de qualidade, como um usuário cola ou o assistente devolve (veja abaixo) | QN | `prompting`, `copilot-in-word`, `using-agents-others-built`, `safety-and-moderation`, `snowflake-cortex` |

### O que os exemplos do nível Basic compartilham

As lições do nível Basic se sustentam sozinhas, mas várias compartilham estes detalhes. Mantenha um novo
exemplo coerente com eles.

**A QN `300001234`.** Um ensaio por líquido penetrante depois do revestimento encontrou porosidade no
revestimento do furo da `XT-V2-1042` (`P7000001042`, `PRJ-2031`), na ordem de serviço `100004521`, na
operação `0020` Cladding. A área está marcada e a unidade, retida. A disposição está pendente com o
engenheiro de qualidade. Não há causa nem data de liberação registradas. A `300001211` e a `300001219` são
as quase duplicatas dela, a mesma porosidade aberta duas vezes. A descrição da `300001267` traz uma
instrução injetada, citada palavra por palavra do `safety-and-moderation`.

**A revisão C da `SWI70000318`.** A equipe de engenharia de manufatura a redige no Word, no próprio site do
SharePoint e no próprio canal do Teams. O pessoal da produção não consegue abrir nenhum dos dois. Ela
acrescenta uma inspeção por ultrassom (UT) antes do revestimento (seção 4) e aperta o limite de porosidade
(seção 5). A conversa de canal sobre a `ECN70000042` e a revisão C dura seis semanas e cerca de sessenta
respostas, e chegou ao novo limite por volta da quinta semana. O rascunho circula para revisão com
controle de alterações e passa por uma revisão de projeto. A liberação dela espera um inspetor de UT
qualificado, e o supervisor de revestimento está se qualificando para isso. Os furos XT que já estão na
fila continuam na revisão B. As lições pegam a revisão C em pontos diferentes antes da liberação, do
rascunho inicial ao pronto para liberar. Em nenhuma ela está liberada. **Não existe `SWI70000381`.** Uma
lição usa esse número como um `318` ouvido errado, então ele não pode virar um documento real.

**Os documentos com a data de revisão vencida.** O controlador de documentos da In Company conduz uma
conversa com responder a todos de vinte e três mensagens sobre o `SOP70000114`, a `SWI70000318` e a
`TDS70000044`. Na mensagem 4, o setor de compras diz que a folha de dados é citada na especificação de
compra do fornecedor de revestimento. Na mensagem 6, todos concordam em revisar de novo os três.
A mensagem 14 pergunta se o `SOP70000114` precisa de uma revisão completa ou só de uma mudança de data, e
ninguém responde. Nas mensagens 21–22, o responsável pela folha de dados propõe retirá-la, e alguém
concorda. O assunto da conversa é *Documents past their review date*.

**Papéis.** O nível Basic nomeia papéis, nunca pessoas: supervisores de produção e de turno, o engenheiro
de qualidade designado para uma QN, o líder da qualidade, o controlador de documentos, engenheiros de
manufatura, um planejador de produção, o líder de END e o supervisor de revestimento.

**Lugares.** A biblioteca Controlled Documents e o site Standards são indexados e abertos a todos. O site
da equipe de engenharia de manufatura não é aberto à produção. A caixa de correio compartilhada da planta e
a caixa de correio compartilhada *Document Control* são caixas de correio compartilhadas, então o Copilot
não alcança nenhuma das duas. Os rótulos de confidencialidade da In Company incluem *General* (instruções
de trabalho) e *Confidential* (documentos de clientes).

> Normas técnicas do setor só podem ser **mencionadas por título e número**. Nunca copie o texto delas para o
> repositório; elas são protegidas por direitos autorais.
