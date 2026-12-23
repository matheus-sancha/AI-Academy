# pt-BR glossary

The terms every pt-BR translation uses: the Basic lessons and overviews, the Basic roadmap, the In Company
scenario, the home page and the course's own page labels (the `UI` table in `_build/course.py`), and the Basic
slide deck, which PR #140 adds (the `deck (...)` rows below are for it). A translation follows this list. A
term it needs that isn't here is added in the same PR, so the next translation finds it. How translation works
overall is in [`course-design.md`](course-design.md), *Translation*.

## Conventions

- **UI labels.** The pt-BR label first, the English one in parentheses: `Selecione **Anexar** (*Attach*)`.
  Until a label has been checked against the pt-BR UI in the tenant, the sentence that carries it sits in
  an `<!-- unknown since=YYYY-MM -->` block. In a block the English lesson marks `verified`, the
  `unknown` block goes inside the `verified` one. The block is hidden from the reader, and no sentence on
  the page says the pt-BR names are unchecked ([#153](https://github.com/matheus-sancha/AI-Academy/issues/153)):
  the build's list of open unknowns is the record. Labels already inside an English `unknown` block need no
  second block, since those blocks can't nest. Once a label is checked, it moves to the table below and its
  `unknown` block is removed.
- **A term's first use** in a lesson may add the English in parentheses and italics, as in
  *fundamentação* (*grounding*), when the reader will meet the English term in the product or in
  Microsoft's documentation. Key terms do this every time.
- **Names stay as they are.** Every name from [`scenario.md`](../_source/course/scenario.md) stays in
  English: document titles (*Cladding Preparation and Inspection*), libraries and sites (Controlled
  Documents, Standards), operations (Assembly & Testing), plants (Plant 1), sensitivity label names
  (*General*, *Confidential*), the column headings of the scenario's spreadsheets (*Yield strength
  (MPa)*), and every document, QN, part, serial and project number. Roles (supervisor, planner) are
  ordinary words and are translated.
- **Product names stay in English**: Copilot, Copilot Chat, Microsoft 365, Word, Excel, PowerPoint,
  Outlook, Teams, SharePoint, OneDrive, OneNote, Edge, Prompt Lab, Prompt Gallery, Work IQ. "O Copilot",
  masculine.
- **Numbers.** Decimals take a comma (`3,0 mm`, `1,5 mm`); times, codes and identifiers are unchanged
  (`34:10`, `XT-V2-1042`).
- **Prompts are translated**, since a pt-BR reader types them in Portuguese. Headings a prompt asks for
  (*Encontrado*, *Onde*) are translated with it, and every later mention of them follows.
- **A word-for-word quote in a prompt stays in English.** When a prompt asks Copilot to keep a phrase from
  an In Company document word for word, the quoted phrase stays in the document's own English, and the rest
  of the prompt is in Portuguese: *Mantenha "not later than the end of the shift" palavra por palavra*. The
  scenario's documents are in English, so a word-for-word quote only works if it matches their text.
- **Register.** *Você*, plain professional Brazilian Portuguese, imperative for instructions (*Confira*,
  *Abra*). Straight double quotes, as in the English.
- **Kept verbatim**: `## TL;DR` (the build styles it by its id), every `{{topic:…}}` and `{{module:…}}`
  macro, every marker, callout type (`> [!NOTE]`) and code span. Mermaid labels are translated; node ids
  are not.
- **A table with an unchecked label.** When any row of a table, such as a *Pitfalls* table, holds a UI
  label not yet checked, the whole table sits in one `unknown` block, label-free rows included: a block
  can't open or close inside a table. Keep the label, pt-BR first with the English in parentheses; don't
  describe the control in words to keep the table outside a block, or the reader can't match it to the
  button.
- **A `<details>` whose `<summary>` holds an unchecked label** is wrapped whole, the same way: one
  `unknown` block opens on the line before `<details>` and closes after `</details>`, since no marker can
  go inside a `<summary>` line. Any block in its answer is dropped, since blocks can't nest.
- **"Rework" is always *reformular / reformulação***, never *retrabalho*, which on the floor is repair work.
  That holds for a passage, a slide or a deck: *"decides most of your rework"* is *decide o quanto você vai
  ter de reformular*.
- **Abbreviations keep the gender of the pt-BR noun they stand for**: *a SWI* and *a LWI* (instrução),
  *a QN* (notificação), *a ECN* (alteração), *a TDS* (folha); *o SOP* (procedimento), *o DGL*, *o PDF*,
  *o PRJ-2031* (projeto). One exception: *o GWI*, masculine, because the course's one GWI, `GWI70000027`, is
  the authoring template, *o modelo*. The *In Company terms* table lists each one.

## Lesson and overview headings

| English | pt-BR |
|---|---|
| Why it matters | Por que isso importa |
| How it works | Como funciona |
| In practice at In Company | Na prática na In Company |
| Using it well | Como usar bem |
| Pitfalls (Symptom, Cause, Fix) | Armadilhas (Sintoma, Causa, Correção) |
| Key terms | Termos-chave |
| What this module is for | Para que serve este módulo |
| Before you start | Antes de começar |
| What you will be able to do | O que você vai conseguir fazer |
| The thread through this module | O fio condutor deste módulo |
| Self-check | Autoavaliação |
| Prompts to try (*Start from:*, *What came back:*, *Improved:*, *Check:*, *Before and after*) | Prompts para experimentar (*Ponto de partida:*, *Resultado:*, *Melhorado:*, *Confira:*, *Antes e depois*) |

## Course page labels

The course's own words, from the `UI` table in `_build/course.py`, not the product's: they need no check in
the tenant and sit in no `unknown` block. A roadmap's curated links keep the English title of the page they
open (*Prompt engineering techniques*); only a descriptor in parentheses is translated (*documentação de IA
do .NET*, *treinamento do Microsoft Learn*).

| English | pt-BR | Note |
|---|---|---|
| roadmap | mapa do curso | *Mapa do curso Basic*, *Abrir o mapa do curso* |
| Section / Topic | Seção / Tópico | the roadmap legend; *{n} seções*, *{n} tópicos* on the home page |
| Assumed (topic) | Pressuposto | the pill on an `assumed` topic |
| Topic Handbook | Guia de tópicos | the roadmap's list of every topic, with its links |
| Start (the roadmap's first node) | Comece aqui | not *Início*, which is *Home* |
| Home / Scenario | Início / Cenário | crumbs and header |
| Module overview / Lessons / Go deeper | Visão geral do módulo / Lições / Para se aprofundar | |
| Pending / In progress / Done / Skip | Pendente / Em andamento / Concluído / Pular | the progress states |
| Optional / Preview | Opcional / Preview | *Preview feature* is *Recurso em preview* |
| Level {n} | Nível {n} | the home page cards |
| Team learning program | Programa de aprendizado para equipes | the home page kicker |
| Slide decks | Apresentações de slides | the home page box |
| Available only in English | Disponível só em inglês | the switch's note |

## AI and prompting terms

| English | pt-BR | Note |
|---|---|---|
| large language model (LLM) | modelo de linguagem grande (LLM) | |
| token | token | |
| training / instruction tuning | treinamento / ajuste por instruções (*instruction tuning*) | |
| stateless | sem estado (*stateless*) | |
| sampling | amostragem | |
| context / context window | contexto / janela de contexto | |
| truncation | truncamento | |
| grounding / grounded | fundamentação / fundamentado | *grounding material*: material de fundamentação |
| hallucination | alucinação | |
| filling a gap / blending / misreading | preencher uma lacuna / misturar / ler errado | the three mechanisms in `hallucination` |
| citation / cite | citação / citar | *quote* (verbatim) is *citar literalmente*; *cite a source* is *indicar a fonte* |
| claim (in an answer) | afirmação | supported / contradicted / unsupported: sustentada / contradita / sem sustentação |
| prompt | prompt | masculine: *o prompt* |
| request | pedido; solicitação | *pedido* in prose, *solicitação* for a single call to the model |
| turn (in a chat) | mensagem | not *turno*, which readers here hear as a work shift |
| standing instructions | instruções permanentes | |
| system message | mensagem do sistema (*system message*) | |
| custom instructions | instruções personalizadas (*custom instructions*) | |
| prompt injection | injeção de prompt (*prompt injection*) | |
| goal / context / source / expectations | objetivo / contexto / fonte / expectativas | the four prompt elements |
| out (give it an out) | saída (dê uma saída a ele) | |
| "not stated" | "não informado" | the gap value prompts ask for |
| "none recorded" | "nenhuma registrada" | |
| zero-shot / one-shot / few-shot | zero-shot / one-shot / few-shot | |
| example leakage | vazamento do exemplo | |
| output format / fixed headings / source column | formato de saída / títulos fixos / coluna de origem | |
| bullet list / numbered list | lista com marcadores (tópicos) / lista numerada | |
| decomposition / extraction step | decomposição / etapa de extração | |
| iteration / test case / run | iteração / caso de teste / execução | |
| follow up (in the chat) | continuar a conversa | |
| agent | agente | |
| "not recorded" | "não registrado" | the gap value the handover-note prompt asks for |
| `[TO CONFIRM]` | `[A CONFIRMAR]` | the placeholder a template prompt asks for; later mentions follow the prompt |
| OK / CHECK | OK / VERIFICAR | the values a check-column prompt asks for |
| rework (a passage) | reformular / reformulação | not *retrabalho*, which on the floor is repair work |
| weak prompt / improved prompt | prompt fraco / prompt melhorado | the labels of a *Prompts to try* before-and-after |
| pattern rows | linhas de padrão | the first rows you fill in by hand; key term in `excelmake` |
| even weight (slides) | peso igual | every slide given the same text and emphasis; key term in `pptlimits` |

## Copilot and Microsoft 365 terms

| English | pt-BR | Note |
|---|---|---|
| tenant | tenant | Microsoft's pt-BR docs say *locatário*; readers say *tenant* |
| work account / personal account | conta de trabalho / conta pessoal | |
| signed in with | conectado com; entrar com | |
| work content | conteúdo de trabalho | |
| semantic index / index / indexed | índice semântico / índice / indexado | |
| permissions / view permission | permissões / permissão de visualização | |
| over-sharing / over-shared | compartilhamento excessivo / compartilhado em excesso | |
| released document / draft | documento liberado / rascunho | |
| shared mailbox | caixa de correio compartilhada | |
| network drive | unidade de rede | |
| library / site / folder | biblioteca / site / pasta | |
| sensitivity label | rótulo de confidencialidade | |
| encryption / encrypt | criptografia / criptografar | |
| enterprise data protection | proteção de dados empresariais (*enterprise data protection*) | |
| retention rules / compliance | regras de retenção / conformidade | |
| consumer AI site | site de IA para consumidores | |
| Responsible AI | IA Responsável | the six principles: imparcialidade, confiabilidade e segurança, privacidade e segurança, inclusão, transparência, responsabilidade |
| accountability | responsabilidade | |
| workbook / deck | pasta de trabalho / apresentação | |
| outline (PowerPoint) | roteiro | |
| speaker notes | anotações do orador | |
| recap (Teams) | recapitulação | the page, in prose; where a lesson names it as the tab or as its key term, it is the **Recapitulação** (*Recap*) label in *UI labels* |
| thread (mail, chat, channel) | conversa (*thread*) | *channel thread*: conversa de canal; *reply-all thread*: conversa com responder a todos |
| inbox / primary mailbox / archive mailbox | caixa de entrada / caixa de correio principal / caixa de correio de arquivo morto | |
| compose box | caixa de redação | |
| transcript / live transcription / organiser | transcrição / transcrição ao vivo / organizador | |
| AI notes / follow-up task | anotações de IA / tarefa de acompanhamento | |
| publisher (of an agent) | quem publicou; publicador | *publicador* only as the key term |
| Double Key Encryption | Criptografia de Chave Dupla (*Double Key Encryption*) | |
| web grounding / work grounding | fundamentação na web / fundamentação no trabalho | |
| governing document / governs | documento que prevalece / prevalece | |
| tracked changes | controle de alterações; alterações controladas | the Word feature / the edits it records |
| comment thread / embedded object | conversa de comentários / objeto incorporado | |
| template | modelo | *modelo* in prose; *template* in a key term's parentheses |
| PivotTable / status bar / formula bar | tabela dinâmica (*PivotTable*) / barra de status / barra de fórmulas | |
| formula completion / formula by example | preenchimento de fórmulas / fórmula por exemplo | |
| merged cells / numbers stored as text | células mescladas / números armazenados como texto | |
| check out / check in (SharePoint) | check-out / check-in | *fazer o check-in* |
| sample slide / placeholder / theme colours, theme fonts | slide de exemplo / espaço reservado / cores do tema, fontes do tema | |
| Slide Master | Slide Mestre (*Slide Master*) | |
| brand kit / on-brand | kit de marca / dentro da identidade visual | |
| stock image / text box / shape | imagem de banco / caixa de texto / forma | |
| briefing (deck) | briefing / apresentação de briefing | |
| insight (Excel) | Insight | key term, kept in English |
| summary / trend / outlier (forms of an insight) | resumo / tendência / valor atípico | `excelask` |
| formula / function / reference / constant / operator | fórmula / função / referência / constante / operador | `excelformula` |
| lookup (a formula) | pesquisa | *build a lookup from another sheet*: montar uma pesquisa em outra planilha |
| Excel table | tabela do Excel | key term in `excelmake` |
| tidy sheet | planilha arrumada | key term in `excellimits` |
| Work source (Excel) | fonte Trabalho (*Work*) | the *Work* label is in *UI labels*; key term in `excelmake` |
| co-authoring / co-authors | editar junto / quem está editando junto | `excellimits`, the Excel `overview` |
| per-prompt limit | limite por prompt | key term in `wordlimits` |
| overflow (text) / overflows | transbordamento / transborda | text that doesn't fit its placeholder; `pptbrand` |
| Prioritize (the Outlook feature, in prose) | priorização | the feature noun, *a priorização*; its uses as a name in `mailtriage` (the TL;DR, the key term) and in the Outlook `overview` (question 3) sit in `unknown` blocks, and the control is the *Priorizar* label in *UI labels* |
| triage | triagem | key term in `mailtriage` |
| rule (Outlook) | regra | key term in `mailtriage`: *as suas próprias regras* |
| chat (Teams) | chat | masculine, *o chat*; the key term in `teamsask` defines it as *uma troca de mensagens* |
| channel / post (in a channel) | canal / publicação | *publicar* for *post*; key term *Canal* in `teamsask` |
| meeting options | opções da reunião | key term in `teamslimits`; the menu itself is the *Opções de reunião online* label |

## UI labels

All of these await the check in the pt-BR tenant, so each use sits in an `unknown` block.

| English label | pt-BR label | Used in |
|---|---|---|
| Personalization → Custom instructions | Personalização → Instruções personalizadas | `anatomy` |
| Your prompts / Share prompt / Team prompts | Seus prompts / Compartilhar prompt / Prompts da equipe | `iterate` |
| Sensitivity | Confidencialidade | `sensitive` |
| Edit / Chat only | Editar / Somente chat | deck (Excel) |
| Agent Mode | Modo Agente | deck (PowerPoint) |
| Insert below / Replace | Inserir abaixo / Substituir | deck (Word) |
| Coaching by Copilot / Apply all suggestions | Orientação do Copilot / Aplicar todas as sugestões | deck (Outlook), `mailmake` (which also writes the short form *Aplicar todas* (*Apply all*), as the English does), the Outlook `overview` |
| Recap | Recapitulação | deck (Teams), `teamslimits`, `teamsrecap` |
| Summary by Copilot / Summarize / Summarize a file | Resumo do Copilot / Resumir / Resumir um arquivo | `mailask` |
| Draft / Draft with Copilot / Generate / Keep it / Help me write / Help me reply | Rascunho / Rascunho com o Copilot / Gerar / Manter / Ajude-me a escrever / Ajude-me a responder | `mailmake` |
| tone / clarity / reader sentiment | tom / clareza / sentimento do leitor | `mailmake` |
| Settings > Copilot > Prioritize | Configurações > Copilot > Priorizar | `mailtriage` |
| "Can't summarise" | "Não é possível resumir" | `maillimits` |
| Open Copilot / Show more / Send / More actions > Summarize thread / Sources | Abrir o Copilot / Mostrar mais / Enviar / Mais ações > Resumir conversa / Fontes | `teamsask` |
| Rewrite with Copilot / Rewrite / Adjust / Make it / Make it sound / Concise / confident / Replace / Edit / Done / Custom Tone | Reescrever com o Copilot / Reescrever / Ajustar / Deixar / Fazer soar / Conciso / confiante / Substituir / Editar / Concluído / Tom personalizado | `teamsmake`, the Teams `overview` |
| View recap / Recording / Transcript / AI notes / Mentions / Speakers / Chapters | Exibir recapitulação / Gravação / Transcrição / Anotações de IA / Menções / Locutores / Capítulos | `teamsrecap` |
| Allow Copilot and Facilitator / Online meeting options > Copilot and other AI / During and after the meeting / Only during the meeting / Off | Permitir Copilot e Facilitador / Opções de reunião online > Copilot e outras IAs / Durante e após a reunião / Somente durante a reunião / Desativado | `teamslimits`, the Teams `overview` |
| Record and transcribe > Start transcription | Gravar e transcrever > Iniciar transcrição | `teamslimits` |
| Built for your org / Built with Power Platform / Add / Built by your org / About / Start over | Criado para sua organização / Criado com o Power Platform / Adicionar / Criado pela sua organização / Sobre / Recomeçar | `usingagents` |
| Auto / Quick Response / Think deeper | Automático / Resposta rápida / Pensar mais a fundo | `m365chat` |
| Chat only (Word) / View more / Summary | Somente chat / Ver mais / Resumo | `wordask` |
| Generate / Regenerate / Auto Rewrite | Gerar / Gerar novamente / Reescrita automática | `wordmake` |
| Apps and more / Create / What do you want to create? / Browse all templates / Browse brand templates | Aplicativos e mais / Criar / O que você quer criar? / Procurar todos os modelos / Procurar modelos da marca | `wordtemplate` |
| Compare (Word review) | Comparar | `wordlimits` |
| Plan / Chat (Excel) | Planejar / Chat | `excelask`, `excellimits` |
| Home > Format as Table / My table has headers | Página Inicial > Formatar como Tabela / Minha tabela tem cabeçalhos | `excelmake`, `excellimits` |
| Select sources / Work | Selecionar fontes / Trabalho | `excelmake` |
| File > Options > Copilot / Copilot Settings | Arquivo > Opções > Copilot / Configurações do Copilot | `excelformula` |
| AutoSave / Calculation Options / Automatic / Excel Workbook | Salvamento Automático / Opções de Cálculo / Automático / Pasta de Trabalho do Excel | `excellimits` |
| "Unsupported file state" | "Estado de arquivo sem suporte" | `excellimits` |
| Add content | Adicionar conteúdo | `pptmake` |
| Select brand / "AI-generated" | Selecionar marca / "Gerada por IA" | `pptbrand` |
| Auto-rewrite / Condense / Make professional | Reescrita automática / Condensar / Tornar profissional | `pptlimits` |

## In Company terms

| English | pt-BR | Note |
|---|---|---|
| quality notification (QN) | notificação de qualidade (QN) | keep the abbreviation *QN*, feminine: *a QN* |
| work instruction | instrução de trabalho | |
| SOP / procedure | SOP / procedimento | |
| document owner | responsável pelo documento | |
| revision (B, C) / current revision | revisão (B, C) / revisão vigente | |
| review date (past) | data de revisão (vencida) | |
| subsea tree | árvore de natal molhada | |
| subsea equipment | equipamentos submarinos | |
| valve body / bore | corpo de válvula / furo | |
| cladding / weld overlay / overlay | revestimento / revestimento por solda | *at cladding*: na operação de revestimento |
| sealing surface | superfície de vedação | |
| dye-penetrant test | ensaio por líquido penetrante | |
| NDT | END (ensaios não destrutivos) | |
| weld prep | preparação de solda | |
| hydrostatic test / hold time | teste hidrostático / tempo de patamar | |
| porosity | porosidade | |
| held (unit) / release | retida / liberação | |
| disposition | disposição | |
| repair / scrap | reparar / sucatear | |
| serial (number) | número de série | |
| team lead / supervisor / shift supervisor | líder de equipe / supervisor / supervisor de turno | |
| planner | planejador | |
| quality engineer | engenheiro de qualidade | |
| production meeting | reunião de produção | |
| the floor (shop floor) | o chão de fábrica | |
| plant | planta | as a common noun; *Plant 1* stays a name |
| material certificate / purchase specification | certificado de material / especificação de compra | |
| yield strength | limite de escoamento | |
| customer agreement / non-disclosure agreement | contrato com o cliente / acordo de confidencialidade | |
| work order | ordem de serviço | the SAP order (`100004521`); not *ordem de produção* |
| operator | operador | a person on the floor; an SAP *operation* is an *operação* |
| document controller | controlador de documentos | |
| technical datasheet (TDS) | folha de dados técnicos (TDS) | feminine: *a TDS*; *a SWI*, *a ECN*, but *o SOP* |
| withdraw (a document) / make obsolete | retirar / tornar obsoleto | |
| purchasing | setor de compras | |
| ultrasonic (UT) check / UT inspector | inspeção por ultrassom (UT) / inspetor de UT | keep the abbreviation *UT* |
| cladding cell / cladding supervisor / NDT lead | célula de revestimento / supervisor de revestimento / líder de END | |
| design review | revisão de projeto | |
| Basic / Intermediate / Advanced (the course's levels) | Basic / Intermediate / Advanced | names, kept: *o nível Basic*; the *roadmap* is the *mapa do curso* |
| headings inside In Company documents | kept in English | template and SOP sections (*Scope*, *Disposition*) and slide titles of existing decks (*Roles*), like the spreadsheets' column headings |
| hold point | ponto de espera | |
| heat / heat number (of bar) | corrida / número da corrida | |
| grade (of material) | classe | the *Grade* column keeps its English heading |
| tensile strength / hardness | limite de resistência à tração / dureza | |
| engineering change (ECN) | alteração de engenharia (ECN) | |
| handover note | nota de passagem de turno | |
| nonconforming part | peça não conforme | |
| toolbox talk | conversa de início de turno | |
| controlled document / released revision | documento controlado / revisão liberada | |
| concession (a deviation permit) | concessão | `pptask` |
| site (a plant location) | unidade | not *site*, which in these lessons is a SharePoint site |
| reference scenario | cenário de referência | the title of `scenario.pt-BR.md` |
| engineered-to-order | feito sob encomenda (*engineered-to-order*) | |
| manifold | manifold | masculine, *o manifold* |
| Factory Acceptance Testing (FAT) | teste de aceitação em fábrica (FAT) | keep the abbreviation *FAT* |
| part / drawing / CNC program | peça / desenho / programa CNC | *número de peça*, *número do desenho* |
| bill of materials (BOM) | lista de materiais (BOM) | |
| operation names (*Machining*, *Cladding*, *Welding*, *Bending*, *Coating*, *Assembly & Testing*) | kept in English | names in the data: *em Machining*, *a operação `0020` Cladding*; in prose, *cladding* is *revestimento* |
| routing hours / actual hours | horas de roteiro / horas reais | the two sides of *Eficiência %*; the SAP *routing* is the *roteiro*, not *roteamento*, which is a query's routing |
| lead time / technical completion | lead time / encerramento técnico | |
| posting / confirmation / reversed (SAP) | lançamento / confirmação / estornado | |
| blocked (work order) | travada | *a `100004521` está travada* |
| superseded revision | revisão substituída | |
| nonconformance | não conformidade | |
| test lead | líder de testes | |
| elongation / dilution / machining | alongamento / diluição / usinagem | |
| PPE | EPI | |
| industry standards | normas técnicas do setor | |
| names of the scenario's agents, environments, records and statuses | kept in English | *In Company Production Assistant*, *FAT checklist helper*, *In Company Agents Test*, *Certificate register*, **Needs review**, *Fictional — for training only*, like the document titles |
| SWI / LWI (work instructions) | SWI / LWI | feminine: *a SWI*, *a LWI* |
| GWI (Global Work Instruction) | GWI | masculine: *o GWI*, since `GWI70000027` is the template, *o modelo* |
| SOP / ECN / DGL (gender) | SOP / ECN / DGL | *o SOP*, *a ECN*, *o DGL* |

## Agent and data terms

Used by the scenario, which describes what Intermediate and Advanced build.

| English | pt-BR | Note |
|---|---|---|
| guided build | construção guiada | |
| capability (area) | (área de) capacidade | |
| tool / topic / skill / harness (Copilot Studio) | ferramenta / tópico / skill / harness | *a skill*; *GitHub Copilot harness* is a name |
| flow / approval flow / flow tool | fluxo / fluxo de aprovação / ferramenta de fluxo | *flow* is the umbrella word: *conhecimento, ferramentas, tópicos e fluxos*; the flow of a well is plain *fluxo* too |
| agent flow / workflow / agent node (Copilot Studio) | fluxo de agente / fluxo de trabalho / nó de agente | two kinds of flow, kept apart: an *agent flow* is the standard harness's, a *workflow* the GitHub Copilot harness's; *um fluxo de trabalho com nós de agente* |
| knowledge source | fonte de conhecimento | |
| security group | grupo de segurança | |
| developer environment / sandbox / production | ambiente de desenvolvedor / sandbox / produção | *a sandbox* |
| escalates to | escala para | |
| write-up (a QN's) | relato | |
| view (Snowflake) | view | feminine, *a view*; *secure view* is *view segura* |
| role / service user / warehouse (Snowflake) | função / usuário de serviço / warehouse | |
| service principal | entidade de serviço (*service principal*) | |
| join | junção | |
| seed (the capstone's data) | seed; popular | *o seed*; *seeds the tables* is *popula as tabelas* |
| capstone / pro-code | capstone / pro-code | *o capstone* |
| abstain case | caso de abstenção | |
| checkpoint | ponto de verificação | |
| AI stack | pilha de IA | *a pilha de IA da Microsoft* |
| activity trace / trace | rastreamento de atividade / rastreamento | |
| connector tool | ferramenta de conector | |
| evaluation / evaluation set (eval set) | avaliação / conjunto de avaliação | *eval set* is the short form of *evaluation set*: the same words |
| evals (eval cases run as code) | evals | kept in English, feminine plural: *as evals*; not *avaliações*, which is *evaluation* |
| grading / graded | atribuição de notas / com notas atribuídas | *graded against six attack classes*: *com notas atribuídas contra seis classes de ataque*; not *avaliação* |
| attack class | classe de ataque | |
| scaffold / ship (capstone stages) | estrutura inicial / entrega | the stages *Seed*, *estrutura inicial*, ..., *evals*, *entrega* |
| refusal guard | proteção de recusa | |
| granted (a permission) | concedida; com permissão concedida | *never granted*: *nunca concedida* |
| chunked (by section) | dividida em blocos | a *chunk* is a *bloco* |
| hybrid query / similarity search | consulta híbrida / busca por similaridade | |
| declarative agent / hosted agent | agente declarativo / agente hospedado | |
| custom engine (agent) | custom engine | kept in English, masculine: *um custom engine* |
| threat modelling | modelagem de ameaças | |
| CI/CD gates | gates de CI/CD | masculine, *os gates*; not *portões* |
| environment variables / managed environments | variáveis de ambiente / ambientes gerenciados | *managed* (a server) is *gerenciado* |
| regression baseline | linha de base de regressão | |
| model retirement (date) | (data de) desativação do modelo | |
| distillation | destilação | |
| rulebook (Copilot Tuning) | livro de regras | |
| resource monitors (Snowflake) | monitores de recursos | |
| hand-over (to another tool) | passagem | *a Copilot Studio hand-over*: *uma passagem para o Copilot Studio* |
| callers (of a function) | chamadores | |
| routing (of a query or request) | roteamento | *o roteamento para a `100004521` travada*; not *roteiro*, which is the SAP routing (*horas de roteiro*) |
| route (a way to build an agent) / sorted onto routes | rota / distribuídos em rotas | `pro-code-agents`; not *roteamento* |
| success criteria / connection identity | critérios de sucesso / identidade da conexão | `what-you-can-already-do` |
| ECN sweep | varredura de ECNs | `pro-code-agents` |
| bench data (FAT) | dados de bancada | *bench readings*: *leituras da bancada* |
| SFT job | job de SFT | masculine, *um job*; *SFT* stays in English |
