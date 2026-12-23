# Course Design — Three Levels

> Agreed in a design interview on 2026-09-13; revised 2026-09-14 (documentation only, no labs);
> **re-cut 2026-09-20 → 2026-09-27 into three levels**, replacing the two-track Beginner/Advanced
> design this file used to describe. The re-cut is recorded ticket by ticket on
> [the restructure map](https://github.com/matheus-sancha/AI-Academy/issues/2); each decision below
> links to the ticket that holds its reasoning.
>
> This file is the **standing design reference for the writing effort**: what a lesson has to look
> like, where it may point and how a claim has to be sourced. Authoring *syntax* — every macro,
> marker and flag — lives in [`_build/README.md`](../_build/README.md) and is not repeated here.
> The three roadmaps in `_source/` own every id, title, flag and link.

## Vocabulary

One word per thing ([#4](https://github.com/matheus-sancha/AI-Academy/issues/4)); these are the words
to use in prose, commit messages and tickets.

| Word | Means |
|---|---|
| **Level** | Basic, Intermediate, Advanced. One roadmap file, one `<level>.html` page. Not *track*, not *tier*. |
| **Module** | A `# ` section of a roadmap: one directory under `_source/course/`. Not *section* in prose. |
| **Topic** | A `## ` entry: one id, one title, its flags and its curated links. |
| **Lesson** | The page that teaches a topic — `<module>/<topic-id>.md`. A topic exists from the moment the roadmap names it; a lesson exists once it is written. |
| **Overview** | A module's own page, `<module>/overview.md`: outcomes, what it assumes, the self-check. (The old `module.md` is gone.) |
| **Assumed pointer** | A topic flagged `assumed`, reusing a lower level's topic id to say *you need this and it is taught there*. Not a topic of its own and never counted as one. |

Module and topic ids are globally unique **slugs**; the old `B*`/`A*` numbering is retired. What the
reader sees in a badge or crumb (`B3`, `I7`, `A11`) is **derived** — level letter plus file position,
stored nowhere ([#21](https://github.com/matheus-sancha/AI-Academy/issues/21)). Reordering modules
renumbers them, so a badge is never an identifier and never appears in prose.

Each level's **assumed-knowledge module is a real module**: it holds badge position 1, so a level's
first content module is `2`. It has caught two tickets out already — count content modules and the
file always holds one more.

## The three levels

| Level | Audience | Promise | Modules | Topics |
|---|---|---|---|---|
| **Basic** | Everyone at the company | Use Microsoft Copilot well: what it is, why it invents things, how to prompt it, what it can see, and Copilot in Chat, Word, Excel, PowerPoint, Outlook and Teams. Nothing here builds anything. | 11 | 37 |
| **Intermediate** | Engineers | Design, build, test and publish an agent in **Copilot Studio**, ending in a guided build followed end to end. | 18 | 108 |
| **Advanced** | Engineers who finished Intermediate | Master the editor agent, then build, ship and operate **pro-code** agents (Agents SDK, Agent Framework, Foundry), with evals, observability, security and ALM — ending in a capstone build written in full. | 17 | 121 |

The levels **stack**: each one opens with an assumed-knowledge module and nothing is taught twice
([#3](https://github.com/matheus-sancha/AI-Academy/issues/3)). Basic doubles as the engineers' entry
gate. Advanced's assumed module draws on **Intermediate only** — Basic sits behind Intermediate's,
so it is not restated a second time
([#23](https://github.com/matheus-sancha/AI-Academy/issues/23)).

**The boundary rule.** A topic belongs to the **earliest level that needs it to ship on that level's
build surface**, recurring later only for genuinely different technique. Basic admits whatever
**changes how a non-builder uses Copilot**, and nothing more. Nothing from the two old roadmaps was
dropped: all 211 topics were redistributed, Snowflake, automation, safety, governance and ALM
included.

**A moved topic is re-pitched, not relocated.** Three tickets in a row found the same thing
([#13](https://github.com/matheus-sancha/AI-Academy/issues/13),
[#21](https://github.com/matheus-sancha/AI-Academy/issues/21),
[#20](https://github.com/matheus-sancha/AI-Academy/issues/20)): text written for an agent builder does
not serve a Copilot user, the id still resolves, and no check notices. When a topic changes level,
re-read every sentence for who it addresses — and check the far side too, because a re-pitch can
silently strip what the *other* level depended on (Intermediate's `output` lost its JSON half that
way).

**Basic is written for one reader**
([#64](https://github.com/matheus-sancha/AI-Academy/issues/64), revised by
[#77](https://github.com/matheus-sancha/AI-Academy/issues/77)). At In Company every reader has Copilot in
Word, Excel, PowerPoint and the Copilot app, and it answers from their work content. The add-on licence
(Microsoft 365 Copilot Premium) adds only a choice of models beyond **Auto**. Basic teaches nothing that
depends on the model, so the prose doesn't split readers: no licence paragraph in overviews, and no
licence `[!NOTE]` callouts. `m365chat` names the three model modes (**Auto**, **Quick Response**,
**Think deeper**) once and says nothing about licences.

Microsoft's docs draw the line elsewhere (Basic tier: Chat grounded in the web only). The tenant pass
([#73](https://github.com/matheus-sancha/AI-Academy/issues/73), 2026-10) settled it with an unlicensed
account: work grounding is on by default in Chat for every employee, and the features Microsoft gates
harder are all available too (meeting recap, mail Prioritize, Teams rewrite, and PowerPoint's
Designer-gated features). So no lesson carries a `[!NOTE]`, and every UI claim in Basic is
`verified tenant` or an open `unknown`. Lessons never state who holds which licence. This is a fact about the real readers, not about
In Company, so it lives here and not in `scenario.md`.

## Pedagogy

| Decision | Choice |
|---|---|
| Delivery | **Purely self-paced documentation.** No facilitator, labs, exercises or environment to provision. Every lesson has to make sense on its own. |
| Practice | **One guided build per engineer level, and no other hands-on.** Worked examples live inside lessons (*In practice*, *Pitfalls*). The scenario's data model exists on paper only, **except** for the slice Advanced's capstone seeds into the reader's own Snowflake (see *The guided builds*). |
| Lesson depth | **Full original textbook** for stable content; short guidance plus a curated link where content moves (Copilot Studio click-paths, preview features, pricing). The course has to hold up as reference documentation. |
| Lesson length | **Basic 600–900 words. Intermediate and Advanced 1,000–1,450** — the pilot's approved band. `opt` / `prev` lessons **390–520** anywhere. ([#13](https://github.com/matheus-sancha/AI-Academy/issues/13)) Advanced counts **prose only**, with fenced code stripped (see *Code in lessons*). Basic's fenced prompt blocks don't count either. |
| Curated links | **2–3 per topic**, each label quoting the target page's **real current title**. Labels inherited from the old roadmaps have been wrong 24 times in one level; compare the label head against the title prefix, not word overlap. ([#21](https://github.com/matheus-sancha/AI-Academy/issues/21), [#23](https://github.com/matheus-sancha/AI-Academy/issues/23)) |
| Self-checks | **Five questions per module**, in `overview.md`, answers hidden in `<details>` and explaining the reasoning rather than stating a verdict. A printed page shows the answers: **every `<details>` opens on `beforeprint`** and closes again on `afterprint`, so this covers more than self-checks. ([#81](https://github.com/matheus-sancha/AI-Academy/issues/81); built by [#86](https://github.com/matheus-sancha/AI-Academy/issues/86)) |
| Assumed-knowledge overview | A **readiness gate**, not a lesson page: no outcomes, a short *how to use this page*, then **6–8** self-check questions whose answers each end by naming the lower-level topic to reread. The build appends the linked list of assumed topics, and the page opens the level's reading sequence. Applies to Intermediate and Advanced; Basic has no assumed module. ([#51](https://github.com/matheus-sancha/AI-Academy/issues/51)) |
| Product name | **Microsoft Copilot** (following Microsoft's own docs), except where a licence name or a link label says otherwise. ([#21](https://github.com/matheus-sancha/AI-Academy/issues/21)) |
| Languages | **English first. Basic is also translated into pt-BR; Intermediate and Advanced stay English-only.** The translation is goodwill, not need, since In Company's readers manage English. See *Translation* below. ([#80](https://github.com/matheus-sancha/AI-Academy/issues/80)) |

### The lesson skeleton

Both variants end in *Go deeper*, auto-filled from the roadmap's links.

| Level | Skeleton |
|---|---|
| Intermediate, Advanced | TL;DR → Why it matters → How it works → In practice at In Company → **Design guidance** → Pitfalls (*symptom → cause → fix*) → Key terms |
| Basic | TL;DR → Why it matters → How it works → In practice at In Company → **Using it well** → *Prompts to try* (lessons of Microsoft Copilot Chat, Copilot in Word, Excel, PowerPoint, Outlook and Teams only) → Pitfalls → Key terms |

Basic renames the fifth slot because its reader designs nothing (settled here, raised by
[#25](https://github.com/matheus-sancha/AI-Academy/issues/25)); the slot's job is unchanged and the
three written Basic lessons already use the new heading.

The six app modules' lessons add *Prompts to try*, practical prompts to copy
([#129](https://github.com/matheus-sancha/AI-Academy/issues/129), [#130](https://github.com/matheus-sancha/AI-Academy/issues/130)): at least three, each with what to
start from, the prompt in a fenced `text` block and what to check, and one of them a worked
before/after. The other Basic modules keep the seven slots.

**Pitfalls is the load-bearing section**, not a footnote. It is where a tenant-dependent step, a
result that differs with nothing to grade it against, and a click-path that has moved all get said
([#12](https://github.com/matheus-sancha/AI-Academy/issues/12)).

### The guided builds

Each engineer level ends in one build the reader follows end to end, and they are **deliberately
asymmetric** ([#12](https://github.com/matheus-sancha/AI-Academy/issues/12),
[#9](https://github.com/matheus-sancha/AI-Academy/issues/9)):

- **Intermediate — `guided-build`, three ordinary lessons** (`whatyouneed`, `theroute`,
  `whenitstalls`). The seven-stage narrative stays **upstream** in
  [copilot-studio-skills](https://github.com/matheus-sancha/copilot-studio-skills); the course hands
  the reader to it rather than re-narrating it, so it cannot drift. No new page type: the skeleton
  above carries all three, with the stage table in `theroute` doing the *what you should be holding
  when a stage ends* job the skeleton has no slot for.
- **Advanced — `capstone-build`, six pages written in full** (scaffold → MCP server over In Company's
  Teamcenter data → agent → evals → ship, with `buildsetup` first because a missing grant surfaces
  three stages later as an empty result set). There is no upstream route here, so there is nothing to
  drift from, and Advanced uses the stage-page treatment Intermediate rejected. **No new Agent Skills
  are authored for Advanced** — that reverses the original framing; see
  [#9](https://github.com/matheus-sancha/AI-Academy/issues/9).

  **The capstone's code and stack** ([#89](https://github.com/matheus-sancha/AI-Academy/issues/89)):
  - **Its own public repo**, `matheus-sancha/technik-capstone`, under the same public-repo rule. Lessons
    link a **release tag hardcoded in the URL** (`…/tree/v1.0.0/<path>`). The build gets no
    `capstone_pin`: the code is the course's own and freezes once built, so a bump is a rare
    find-and-replace across lessons.
  - **Python throughout**: MCP Python SDK **v2** (spec 2026-07-28), Agent Framework for Python,
    `snowflake-connector-python`, and the Foundry evaluation SDK. Lessons may say that .NET equivalents
    exist, but the capstone has no .NET path.
  - **The data is real Snowflake, seeded by the repo.** A script creates `TECHNIK_DW.OPS`, at least the
    tables the three tools and the eval set read, the two views and the `TECHNIK_AGENT_RO` /
    `TECHNIK_AGENT_WH` / `TECHNIK_AGENT_SVC` grants from the scenario's *Agent identity*, plus a third
    view, `V_OPERATION_DOCUMENTS`, and its grant for the MCP server's operation tool. `stagemcp` teaches
    it as a new view for a new question, and the Intermediate lessons keep their four grants. Rows come from
    `scenario.md`, deliberate flaws included. The reader runs it into **their own** Snowflake (a trial
    account works) and `buildsetup` checks the grant.
  - **The runtime: Agent Framework, then a Foundry hosted agent.** The agent is Agent Framework code
    calling a Foundry model deployment, with the MCP server as its tool source. Stage 5 deploys it as a
    hosted agent in Foundry Agent Service with an Entra Agent ID and tracing. The M365 Agents SDK and a
    Teams channel are core-module topics, not a capstone stage.
  - **The evals: Agent Framework's `evaluate_agent` at stage 4, the Foundry Action at stage 5**
    ([#125](https://github.com/matheus-sancha/AI-Academy/issues/125)). `evals/run.py` grades the eight
    cases with three code checks. A live run adds Foundry's intent resolution, task adherence and tool call
    accuracy judges. The report compares against `evals/baseline.json` and blocks only on a regression.
    The case that fails on purpose, `rev-03`, is a tool-backed wrong answer that only a grader catches.
    `microsoft/ai-agent-evals` needs a deployed agent, so it runs at `stageship`. Three
    cases were rewritten to fit the three tools, so the capstone's eval questions differ from the ones
    the Intermediate lessons ask their own agents.
  - **The ship: two deployments, one identity** ([#126](https://github.com/matheus-sancha/AI-Academy/issues/126)).
    The MCP server runs on **Azure Container Apps** over stateless streamable HTTP (Bicep in `infra/`,
    the Snowflake key from Key Vault). The agent runs as a **Foundry hosted agent** (Responses protocol,
    `azure.yaml`) and reaches the server through a **Foundry toolbox**, whose connection authenticates
    as the agent's **Entra Agent ID**. The server's Entra app requires its `Teamcenter.Read` role, and
    the reader assigns that role to the agent's identity after `azd up`. Tracing connects Application
    Insights to the project, a portal step. The hosted code adds no instrumentation. The release
    workflow gates on `evals/run.py`, then deploys, and `microsoft/ai-agent-evals` compares the new
    version with the old in a report that doesn't block, because the Action has no fail threshold.
    The hosted server always streams, which the stage 3 refusal guard skipped, so `stageship` teaches
    the guard's streaming half.
  - **It never runs live before `v1.0.0`** ([#127](https://github.com/matheus-sancha/AI-Academy/issues/127)).
    Nobody runs it against a real Snowflake or Azure account. Each stage is done when its offline
    checks pass: a pytest suite whose fakes stand in for the Snowflake cursor and the Foundry model,
    fed from `seed/data/`. The processes really start, too. The MCP server answers a client over stdio,
    the agent loop runs against a fake chat client, the eval workflow runs green in GitHub Actions on
    the fakes, and the deployment files lint. The tag goes on after an offline clean-checkout run. The
    course says this **once**, plainly, in the capstone overview and `buildsetup`: the code is tested
    offline only, and the reader's run is its first live one. Credentials live only in a gitignored
    local `.env`.

### Code in lessons

Advanced is the first level whose lessons carry program code. Intermediate's blocks are SQL, XML,
JSON and Markdown excerpts. The conventions ([#90](https://github.com/matheus-sancha/AI-Academy/issues/90)):

- **Languages.** Program code is **Python only**, like the capstone. Artifacts use their native format:
  SQL, JSON or YAML manifests, Markdown, and Bicep where a topic needs it. A .NET or TypeScript SDK is
  named in prose and never shown. Every fence carries a language tag.
- **Shell.** Terminal commands are **PowerShell only**, fenced `powershell` even when the command reads
  the same in every shell. Environment variables are written `$env:NAME`.
- **Length.** A block shows **one idea in at most 25 lines**. Anything longer is cut to its
  load-bearing lines, with `# …` marking each elision, and links the full file.
- **Linking the capstone.** An excerpt opens with one italic caption line that links the file **at the
  tag with a line range**:

  ```markdown
  *From [`server/tools.py`, lines 12–34](https://github.com/matheus-sancha/technik-capstone/blob/v1.0.0/server/tools.py#L12-L34):*
  ```

  Use `blob/` for a file and `tree/` for a directory. The tag is frozen, so the anchors hold. A tag
  bump re-checks every line range along with the tag itself.
- **Sourcing.** Code **copied verbatim from the capstone at the tag** needs no marker: its
  caption is the source, and the one statement above covers that it never ran live. Product
  behaviour a capstone page describes (what VS Code negotiates, what a trace shows) follows the
  ordinary sourcing tiers below. A data figure the seed reproduces counts as checked by the offline
  tests. Any other code is **adapted from a sample in one of the topic's curated
  links**. It is a doc claim, in a `volatile` block if the API is in preview. Code that neither ran nor
  comes from a doc sample goes in an `unknown` block. Never write unmarked code from memory.
- **Placeholders.** Python never holds a value. It reads `os.environ["SNOWFLAKE_ACCOUNT"]`, loaded from
  the gitignored `.env`. Commands and config use the `<your-…>` form of the public-repo rule
  (`<your-account>`, `<your-foundry-endpoint>`, `<your-subscription-id>`). Names the seed script
  creates (`TECHNIK_DW`, `TECHNIK_AGENT_RO`) appear literally. Don't show fake keys or GUIDs, so that
  secret scanners never fire.
- **The word band counts prose only.** Strip fenced blocks before counting:

  ````bash
  awk '/^[ \t]*(```|~~~)/{f=!f;next} !f' <lesson>.md | wc -w
  ````

  A writing ticket reports prose words
  against the band, plus the lesson's total code lines. The 25-line cap is what bounds the code.

## The scenario

**One scenario for all three levels, as a technical reference rather than a story**
([#11](https://github.com/matheus-sancha/AI-Academy/issues/11),
[#18](https://github.com/matheus-sancha/AI-Academy/issues/18)). `_source/course/scenario.md` holds
In Company's operation chain, systems, identifier formats, the 13-table model, five deliberate data
flaws, the Production Assistant's seven capabilities and the document set. Personas, the business
narrative and the industry intro were **deleted** — no lesson may reintroduce a persona name.

Worked examples are **standalone**: no example depends on an earlier module. The scenario page keys
its example tables on module slugs, and states which part of itself each level may use:

- **Basic — the document layer only.** No data model, no SQL, no table names.
- **Intermediate and Advanced** — the full model.

One object (`SWI70000318`) is met at three depths as the reader climbs.

## Cross-references

**No hand-written path, no id, no level name.** Every reference to another part of the course goes
through `{{topic:<id>}}` or `{{module:<id>}}`, which render the target's current title and resolve
against the **roadmap**, not the filesystem — so a target with no lesson yet links to its roadmap
entry and retargets itself when the lesson lands
([#13](https://github.com/matheus-sancha/AI-Academy/issues/13),
[#19](https://github.com/matheus-sancha/AI-Academy/issues/19)).

The rule is *no path, no id, no level name* for a reason: the switchover's reference count looked for
retired **ids** and therefore could not see 18 plain relative links like
`[Context & Context Window](context.html)`, two of which a module split silently broke
([#20](https://github.com/matheus-sancha/AI-Academy/issues/20)). A stale **level name** ("the Beginner
track") carries no id either, and survived two id sweeps.

`{{topic:<id>#section}}` deep-links to a section. **The build never checks a `#fragment`** — not in a
macro and not in a link — so the rule for writers is *keep the heading you name*. A target with no
lesson yet drops the anchor. (This corrects an older claim in this file that the build catches broken
internal links: it checks the **file**, only ever the file.)

Assumed knowledge is not written as a link at all: it is the topic flag **`assumed`**, which states no
target, because globally-unique ids let the build resolve it
([#16](https://github.com/matheus-sancha/AI-Academy/issues/16)).

## Sourcing: doc, tenant, unknown

**No bare assertions** ([#15](https://github.com/matheus-sancha/AI-Academy/issues/15)). Every product
claim is sourced one of three ways (a slide deck traces its claims to lessons instead, below):

| Tier | For | How it is written |
|---|---|---|
| **Doc** | The default — most claims. | Cited to Microsoft documentation. |
| **Tenant** | Claims a reader **acts on**, where being wrong makes them do the wrong thing. | `<!-- verified tenant=YYYY-MM -->`, hidden from the reader, aged by the build. |
| **Unknown** | Nobody has checked. | `<!-- unknown since=YYYY-MM -->`, hidden from the reader, counted and aged by the build. |

An open unknown is legitimate content; only a stale one fails `--strict`. **Readers don't see the
marker.** Matheus decided on 2026-12-23 to hide the *Not yet verified* box on every page
([#153](https://github.com/matheus-sancha/AI-Academy/issues/153)): the block's text renders as ordinary
prose, so it must read as prose, and the marker stays in the source so the build still lists, counts and
ages every open one. **Silence in the source is not an option** — a reader told that skills don't reach a
running conversation, and told nothing about tools, will assume tools behave the same way, so the marker
goes next to the fact the wrong generalisation would hang off, and its text says what the pages don't.

**A slide deck sources through its lessons.** A slide has no room for a citation and no marker syntax, so
each slide of a deck in `_source/slides/` names the topics or modules it draws on (`<!-- from: … -->`), and
says only what those lessons say. The build fails a slide that names none, or names one outside the deck's
level. Whether the slide matches its lessons is a review check, not a build check.

**Where a claim can be marked matters.** All three markers are **lesson syntax**. The roadmap format
has no marker mechanism, so a topic description cannot carry an unknown — keep an unverified assertion
out of the roadmap and make it in the lesson, where it can be marked
([#22](https://github.com/matheus-sancha/AI-Academy/issues/22)).

A contradiction between the course and the skills repo is **fixed upstream**: the course marks it
unknown, the fix lands upstream, upstream cuts a release, the course bumps its pin, the marker comes
off. The two repos never disagree in front of a reader mid-build. Two claims sat at this stage —
the 8-skill cap and whether an added tool reaches a running
conversation. The second is now **documented** — the GitHub Copilot harness testing page says a new tool
reaches the next turn, found by [#30](https://github.com/matheus-sancha/AI-Academy/issues/30) — so what
remains is checking upstream agrees; an added **knowledge source** is still unknown. The cap is
settled: the tenant check ([#57](https://github.com/matheus-sancha/AI-Academy/issues/57), 2026-10) put
more than eight skills on one agent and used one past the eighth, so upstream v0.3.2 and the course's
`addskill` and `installing` both say the cap does not hold on this harness (`verified tenant`).

## The skills pin, and the checklist for bumping it

Intermediate's `guided-build` and `the-six-skills` depend on a repo this course does not own, and that
repo cut **five releases in eight hours** on 2026-09-20
([#14](https://github.com/matheus-sancha/AI-Academy/issues/14)). So:

- The course pins a **named release tag** — not `latest`, not `main`, not a SHA — declared once as
  `skills_pin:` in `_source/intermediate.md`'s front matter and substituted everywhere via
  `{{skills-version}}` / `{{skills-release-url}}`. Today: **v0.3.2**.
- The pin is **stated to the reader** on the page, so someone returning months later can tell whether
  what they downloaded matches what they are reading.
- The dependency is **bounded to two modules**. Intermediate's module list stands on its own
  pedagogical merits and does **not** track the upstream route; the blast radius of an upstream change
  is `guided-build`, `the-six-skills` and a version string.
- Drift is detected by **`check_links.py`**, which is already the one script allowed online.
  `build.py` stays offline and deterministic, because the course is opened over `file://`.

**When the pin moves, re-check in this order:**

0. Does `docs/research/copilot-studio-skills-survey.md` still describe the pinned release? *(It does
   at v0.3.2: v0.3.1 was cut in [#49](https://github.com/matheus-sancha/AI-Academy/issues/49) to tag what
   the survey described, and v0.3.2 in [#57](https://github.com/matheus-sancha/AI-Academy/issues/57)
   changes only the skill-cap wording, which the survey now records.)*
1. Did the stage count or order change? → `guided-build`
2. Was a skill renamed, added or removed? → `the-six-skills`
3. Did any constraint change (the 8-skill cap, the 8,000-character instruction ceiling, the mandatory
   instruction sections)? → `writing-instructions`, `agent-skills`
4. Do the survey's findings still hold? → re-run the sourcing policy above over anything that moved.

## One course, with a door at the Basic seam

The two seams are not alike ([#17](https://github.com/matheus-sancha/AI-Academy/issues/17)): Basic →
Intermediate goes from *everyone* to engineers and is a continuation for only a few readers, while
Intermediate → Advanced is the same reader carrying on. So the pager differs per seam:

- **Basic** ends on its closing module and the lesson pager **stops there**. The offer to continue is
  a soft link on the roadmap page (*"Want to build agents?"*), not a push. Basic's front matter has no
  `continues:`.
- **Intermediate** sets `continues: yes`, so its last page carries on to **`advanced.html`** — the
  roadmap, not Advanced's first lesson, because that is the only page where a level's assumed
  knowledge is listed.
- **Search is one flat index** with a level badge on every result. Filtering by level was rejected:
  stacking means an Intermediate reader *should* find a Basic page.

## Translation

**Only Basic is translated into pt-BR**
([#80](https://github.com/matheus-sancha/AI-Academy/issues/80)). Almost no reader needs it, and no
rule asks for it, so translation goes where it reaches the most people for the least upkeep: Basic is for
everyone and has 37 short lessons. Intermediate and Advanced are for engineers, who read English docs
anyway. How it works ([#85](https://github.com/matheus-sancha/AI-Academy/issues/85)):

- **Production.** Claude drafts each pt-BR page and the maintainer reviews and approves it before it
  lands. There is no external translator.
- **Scope.** All 37 lessons **and every module overview** (outcomes and self-checks), so a pt-BR reader
  can go end to end through a module. Overviews translate like lessons, as `overview.pt-BR.md`
  ([#131](https://github.com/matheus-sancha/AI-Academy/issues/131)). The home page, the Basic roadmap and
  `scenario.md` translate too, so a pt-BR reader stays in Portuguese around the lessons
  ([#151](https://github.com/matheus-sancha/AI-Academy/issues/151)); the search index stays English.
- **The switch.** Every page shows the EN / pt-BR switch in its header. A page with no pt-BR version shows
  pt-BR unlinked, with *Disponível só em inglês*, never a dead link. A pt-BR page links to the pt-BR version
  of each page it points at wherever one exists, and to English otherwise
  ([#150](https://github.com/matheus-sancha/AI-Academy/issues/150)).
- **UI labels.** The pt-BR label comes first, with the English in parentheses: `Selecione **Anexar**
  (*Attach*)`. Each label is checked once against the real pt-BR UI in the tenant.
- **Terms.** Every translation uses the terms and conventions in
  [`pt-BR-glossary.md`](pt-BR-glossary.md), and adds any new term there in the same PR.
- **Upkeep.** Any change to an English Basic lesson or overview, a re-verified `volatile` block
  included, to the Basic roadmap, to `scenario.md` or to the home page's strings (`UI["en"]["index"]` in
  `_build/course.py`) updates its pt-BR counterpart **in the same commit**. pt-BR never lags.
- **Staleness.** Each pt-BR file records a short hash of the English file it translates in its front
  matter (`source: <hash>`), and `build.py --strict` **fails** when the hash no longer matches or is
  missing. After updating a translation, `python _build/source_hash.py <file>` records the new hash.
- **The slide deck.** *How to use Copilot* (`_source/slides/`) is translated whole, as
  `copilot-intro.pt-BR.md`, and the build fails if its slides, layouts or `from:` lessons drift from the English
  deck's. It has no `source:` hash yet.
- **When.** The translation runs as its own effort **after Advanced is written**: build support first
  (overview translations, the source hash and its `--strict` check: done in
  [#131](https://github.com/matheus-sancha/AI-Academy/issues/131)), then one module at a time, then
  the pt-BR label check.

## Delivery & tooling

- **Repository:** source lives in the **public** GitHub repo `matheus-sancha/AI-Academy`: `_source/`,
  `_build/`, `docs/`. Built HTML, PDFs and slide decks are **not** committed.
- **Public-repo rule:** only the fictional company In Company (identifier formats and document codes
  follow the maintainer's conventions, but every value is invented) and placeholders
  (`<your-account>`). No real organization names, tenant or account identifiers, internal URLs or
  tenant screenshots, and never credentials or `.env` files.
- **Working copy:** cloned **outside OneDrive** so OneDrive never syncs `.git`. `build.py` writes to
  `--out DIR`, else `AI_ACADEMY_OUT`, else `dist/`; the maintainer points `AI_ACADEMY_OUT` at the
  OneDrive share.
- **Distribution:** files only (HTML + PDF, and the slide decks as `.pptx`, shared over OneDrive).
  Everything must work from `file://` — no `fetch`, a search index inlined into the JS, relative links
  only.
  Both former risks here are tested: the inlined search answers in 1–2 ms over `file://` at 296
  entries ([#76](https://github.com/matheus-sancha/AI-Academy/issues/76)), and readers print lesson
  pages to PDF from their own browser
  ([#54](https://github.com/matheus-sancha/AI-Academy/issues/54)).
- **Progress** is stored per browser under **`aiem:<topic-id>`** — no level segment, so a topic keeps
  its ticks when it changes level. Roadmap node, lesson and assumed pointer share the one key.
  `progress.js` migrates the old `aiem:<track>:<MODULE>-<topic>` keys once per browser; delete it a
  release or two after the re-cut ships.

```
_source/
  basic.md  intermediate.md  advanced.md     roadmaps: ids, titles, flags, links, front matter
  course/
    scenario.md                              In Company: systems, identifiers, data model, flaws
    how-copilot-works/
      overview.md                            outcomes, assumed knowledge, self-check
      llm.md  context.md  hallucination.md   lessons (file name = topic id)
      overview.pt-BR.md  llm.pt-BR.md        optional translations, each with `source: <hash>`
  slides/
    copilot-intro.md                         a slide deck: a heading per slide, notes, from: lessons
    copilot-intro.pt-BR.md                   its translation, kept to the same slides
```

### What the build enforces

Run `python build.py --strict` before anything ships; `python check_links.py <level>.md` verifies
external links and the pin. Full syntax and flag reference:
[`_build/README.md`](../_build/README.md).

| Enforced | Not enforced |
|---|---|
| Duplicate module or topic ids, across every level | `#fragment` targets, in links or macros |
| A lesson in the wrong module's directory; orphan lessons | Whether a lesson sits in its level's word band |
| An `assumed` pointer to an unknown id, or to the same or a higher level | Whether a moved topic was re-pitched for its new reader |
| Unresolvable `{{topic:}}` / `{{module:}}` targets | The core / reference split (below) |
| Broken relative links — the **file**, never the fragment | Whether a link label matches its target's real title |
| Malformed markers; `volatile` / `tenant` / `unknown` blocks older than 6 months | |
| A full lesson that does not open with `## TL;DR` | |
| `continues: yes` on the last level; two roadmaps declaring different `skills_pin` values | |
| A deck slide with no speaker notes, or (past the title slide) no `from:` | Whether a deck slide says only what its `from:` lessons say |
| A deck `from:` naming a topic or module outside the deck's level | |
| A pt-BR deck whose slides, layouts or `from:` lessons differ from the English deck's | |

**Topics with no lesson are counted, never a failure** — `--strict` included. That is a deliberate
demotion (2026-09-20): 249 unwritten topics would otherwise make the release gate unreachable for the
whole writing effort, and the count doubles as its progress meter.

### The one convention the build cannot check

Each engineer level orders its modules as a **core path** ending in the guided build, followed by
**reference modules** a reader visits on demand (`snowflake-sql`, `automation-and-workflows` in
Intermediate; `llm-internals`, `advanced-rag`, `snowflake-cortex`, `automation-advanced`,
`models-and-fine-tuning` in Advanced), with a closing module last where there is one.

This is an **editorial convention, and nothing enforces it**
([#22](https://github.com/matheus-sancha/AI-Academy/issues/22)). The roadmap format has no
core/reference distinction: the split is carried by file order plus one sentence in the module intro
(*"Reference, not a read-through. Come here when…"*), and a later edit can interleave a reference
module back into the core path with no warning. Keep reference modules last, and keep that intro
sentence — it is the only signal the reader gets.

## Scope

| | Modules | Topics | Lessons written | Remaining |
|---|---|---|---|---|
| Basic | 11 | 37 | 37 | 0 |
| Intermediate | 18 | 108 | 108 | 0 |
| Advanced | 17 | 121 | 121 | 0 |
| **Total** | **46** | **266** | **266** | **0** |

Kept current by the writing effort: every ticket on
[the Intermediate writing map](https://github.com/matheus-sancha/AI-Academy/issues/26),
[the Basic writing map](https://github.com/matheus-sancha/AI-Academy/issues/63) and
[the Advanced writing map](https://github.com/matheus-sancha/AI-Academy/issues/87) updates this
table, the paragraph below it and the first open risk as it closes. `build.py` prints the remaining
count on every run, so the table is checkable against the build rather than trusted.

**Advanced's tenant pass** ([#118](https://github.com/matheus-sancha/AI-Academy/issues/118), 2026-11):
the maintainer worked an 82-item live checklist covering 137 of Advanced's 329 `volatile` and `unknown`
blocks, marked every item *Holds* with no notes, and the 87 `volatile` blocks on it became
`verified tenant=2026-11`. The 50 `unknown` blocks on it stay `unknown`, because *Holds* names no result
for them (which A2A card path is right, what a blocked prompt returns, whether `PRECEDING` works). The other
192 blocks keep their tags: 146 Azure and Foundry claims for which no account exists, 43 that are docs-only
or about the course's own structure, and 3 code samples covered by the capstone's offline tests, which has
never run live. `build.py --strict` passed then with 190 unknowns open, the oldest since 2026-09.

Module counts include each level's assumed-knowledge module; the 42 assumed pointers are not topics.
Measured on the finished pages, Advanced's 121 topics come to **184,684 words**: 108 full lessons 151,598,
13 short 6,633 and 17 overviews 26,453, the readiness gate included. The five reference modules are 63,079 of that
([#82](https://github.com/matheus-sancha/AI-Academy/issues/82)). This replaces the 225–245k estimated
before Basic was written, and the ~170k estimated before Advanced was. Every topic has a lesson: the course is 313 pages,
**388,033 words**, re-measured as the page count of the course's Markdown files and the prose words of every one
([#120](https://github.com/matheus-sancha/AI-Academy/issues/120)). Advanced's modules — `developer-tooling`, `agent-harness`, all of
`context-engineering`, `authoring-skills`, all of `building-mcp-servers`, all of
`advanced-tools-and-multi-agent`, all of `pro-code-agents`, all of
`evaluation-and-observability`, all of `security-advanced`, all of
`alm-and-governance`, all of `capstone-build`, all of `llm-internals`, all of `advanced-rag`, all of `snowflake-cortex`, all of `automation-advanced` and all of `models-and-fine-tuning` — landed at **1,406–1,451**, **1,401–1,434**, **1,349–1,449**,
**1,394–1,449**, **1,359–1,450**, **1,443–1,448**, **1,338–1,448**, **1,334–1,442**, **1,322–1,446**, **1,222–1,439**, **1,127–1,327**, **1,303–1,447**, **1,347–1,447**, **1,294–1,448**, **1,421–1,440** and **1,215–1,446 prose words** per
full lesson against the 1,000–1,450 band, with
all thirteen short lessons at **470**, **501**, **501**, **510**, **512**, **513**, **513**, **517**, **517**, **519**, **520**, **520** and
**520** against 390–520. Those ranges are **re-measured** with the `awk` command above, because
the figures first recorded for `developer-tooling` and `context-engineering` were mis-counted: the
files never changed, and exactly one Advanced lesson has ever exceeded the cap — `localenv`, at
**1,451**, by a single word. The full read ([#120](https://github.com/matheus-sancha/AI-Academy/issues/120)) re-measured every page
and moved ten lessons by between 1 and 55 words, so the ranges above are final, and `localenv` is still the one lesson over the cap. Nearly every full lesson has needed trimming to fit, and twelve writing
tickets in a row landed hard against the cap. The thirteenth, the first half of `alm-and-governance`,
did not: it needed no trim, and two of its four lessons sit more than 200 words under. The fourteenth, the
second half, went back to type: `managedenvs` first came to 1,463 and needed a trim, and the short
`agentkit` first came to 580, 79 words over its top, before landing at 501. Its other lessons, `agent365` at
1,404 and `costs` at 1,393, fit without one. The first half's sources were process guidance, with fewer claims
to cover per page. The fifteenth, `capstone-build`, needed no trim either: its six stage pages came in at 1,127,
1,150, 1,261, 1,306, 1,314 and 1,327 (`stagescaffold` lowest, `buildsetup` highest), because the code they
quote sits outside the count. Their 259 lines of code sit in blocks of at most 25 lines each, and the overview has
1,211 prose words and no band. The sixteenth, the first half of `llm-internals`, went back to type on three of its
five lessons: `reasoning` first came to 1,577, `embeddings` to 1,516 and `transformers` to 1,513, and they landed at
1,447, 1,443 and 1,444. `tokenbudget` (1,384) and `params` (1,303) fit without a trim, and the half has no short
lesson. Its sources were the thinnest yet, so each lesson spends words saying what the pages do not document. The
seventeenth, the second half of `llm-internals`, went back to type on two of its three full lessons: `functioncalling`
first came to 1,564 and `latency` to 1,560, and they landed at 1,438 and 1,442. `structured` fit without a trim, at
1,360, and the short `deploytypes` came to 470 on its first draft. So the band's ceiling — not its floor — stays this
level's constraint. The short form's ceiling binds harder still: three of the thirteen short lessons landed on 520
exactly and a fourth on 519, and only `plugins`, `byom`, `redteam`, `agentkit`, `distill` and `copilottuning` have a few words to spare, with
`deploytypes` the one that has real room. The eighteenth, the first half of `advanced-rag`, went back to type on three of its
five lessons: `vector` first came to 1,488, `agentic` to 1,516 and `cortexsearch` to 1,460, and they landed at 1,420, 1,442
and 1,430. `chunking` (1,355) and `hybrid` (1,347) fit without a trim, and the half has no short lesson. The nineteenth, the
second half of `advanced-rag`, went back to type on two of its four lessons: `cortexanalyst` first came to 1,650 and
`rageval` to 1,518, and they landed at 1,447 and 1,438. `routing` (1,388) and `grounded` (1,375) fit without a trim, and
the half has no short lesson either, so the module has none. The twentieth, the first half of `snowflake-cortex`, went back to
type on one of its four lessons: `qualify` first came to 1,538 and landed at 1,425. `semistructured` (1,294), `performance`
(1,349) and `sfgov` (1,425) fit without a trim, and the half has no short lesson. The twenty-first, the second half of
`snowflake-cortex`, went back to type on one of its four lessons: `aisql` first came to 1,591 and landed at 1,448.
`cortexagents` (1,444), `sfintegrate` (1,426) and `sfcost` (1,410) fit without a trim, and the half has no short lesson,
so the module has none. Three of the four lean on pages that are thin on the claim the roadmap made (`aisql`'s own page
has no SQL and no cost), so they cite the function and cost pages beside it, and the roadmap now lists those. The
twenty-second, `automation-advanced`, was written in one ticket and went back to type on six of its seven lessons:
`errors` first came to 1,590, `detvsagentic` to 1,649, `promptsadv` to 1,547, `wfagentnodes` to 1,551, `longrunning`
to 1,518 and `docpipelines` to 1,481, and they landed at 1,421, 1,429, 1,424, 1,432, 1,438 and 1,437. `flowtools` came to
1,440 on its first draft. The module has no short lesson. Its sources are short overview pages and community
articles, so each lesson spends words on what the pages do not say. The twenty-third, the first half of
`models-and-fine-tuning`, went back to type on one of its four lessons: `lifecycle` first came to 1,517 and landed at
1,440. `decide` (1,327), `finetune` (1,428) and `dataprep` (1,215) fit without a trim, and the half has no short lesson.
The roadmap's overview page was the classic-portal one, which says it applies only to that portal, so the four lessons
follow the current *Fine-tuning in Microsoft Foundry* page and the roadmap now lists it.
The twenty-fourth, the second half of `models-and-fine-tuning`, went back to type on three of its four lessons and
finishes the level's lessons: `serving` first came to 1,553 and landed at 1,423, and the two short lessons came to 611
(`distill`) and 656 (`copilottuning`) and landed at 517 and 513. `modellifecycle` fit without a trim, at 1,411. The module
has six full lessons and two short ones. Its overview has 1,559 prose words and no band. The roadmap's `distill` link was the classic page, whose single mention of distillation is one
clause, so the lesson follows the current page and the synthetic-data page beside it.

## Build order

1. ✅ `build.py`: Markdown library, lesson pages, inlined search, marker handling, macros, derived
   badges, `--strict`. Syntax documented in `_build/README.md`.
2. ✅ `scenario.md` as a technical reference.
3. ✅ **Pilot slice** (2026-09-14, reviewed and approved): lesson length, tone, depth, the In Company
   examples and the self-checks all kept. See *Pilot outcomes*.
4. ✅ **Three-level re-cut** (2026-09-27): `basic.md`, `intermediate.md`, `advanced.md` written and
   live, the pilot's two modules migrated and re-pitched, `--strict` passing.
5. ◆ **Lesson prose for every topic**, and an overview per module, a level at a time. Intermediate
   ([map #26](https://github.com/matheus-sancha/AI-Academy/issues/26)) and Basic
   ([map #63](https://github.com/matheus-sancha/AI-Academy/issues/63)) are written and published.
   **Advanced is one writing map** ([#83](https://github.com/matheus-sancha/AI-Academy/issues/83)),
   [the Advanced writing map](https://github.com/matheus-sancha/AI-Academy/issues/87), worked
   sequentially:
   1. **The capstone code, built first**, so core lessons can point at working code.
   2. **The core modules** in roadmap file order, `developer-tooling` to `alm-and-governance`.
   3. **The capstone's six stage pages**, written against the code already built.
   4. **The reference modules last**, in file order. Each gets **full lessons**, like Intermediate's
      ([#82](https://github.com/matheus-sancha/AI-Academy/issues/82)). If authoring stalls, this is the
      part left unwritten.
   5. Reconcile the scenario, read the level end to end, publish.
6. **pt-BR translation of Basic**, as its own effort once Advanced is written. See *Translation*.

## Pilot outcomes

Settled by writing the pilot's two modules, and still binding:

| Question | Answer |
|---|---|
| **Self-check format** | Per module, in `overview.md`, five questions in `<details><summary>` so the answer is hidden until asked for and prints expanded ([#81](https://github.com/matheus-sancha/AI-Academy/issues/81)). Answers explain the reasoning. |
| **Lesson length** | Full lessons land at 1,000–1,450 words; `opt` lessons at 390–520. Confirmed as *not too long* in review. Basic's narrower 600–900 band came later, from re-framing three of these lessons for a non-builder. |
| **Links to unwritten topics** | Handled by the macros above — `{{topic:}}` links to the roadmap entry until the lesson exists. (The pilot hand-wrote `../../beginner.html#B5`; that is exactly what broke.) |
| **Where the scenario lives** | `_source/course/scenario.md` → `course/scenario/index.html`. Lessons link to it rather than restating the model. |
| **Standalone examples** | Confirmed workable: examples specify their own starting point, so a reader who skipped a module loses nothing. |

## Open risks

- **Authoring volume — accepted, not solved.** Advanced's 121 topics at ~185k words are the single
  biggest commitment left on this course; the readiness gate, `developer-tooling`, `agent-harness`,
  `context-engineering`, `authoring-skills`, `building-mcp-servers`,
  `advanced-tools-and-multi-agent`, `pro-code-agents`,
  `evaluation-and-observability`, `security-advanced`, `alm-and-governance`, `capstone-build` and
  `llm-internals`, `advanced-rag` and `snowflake-cortex` and `automation-advanced` and `models-and-fine-tuning` are written, so every one of the 121 topics has a lesson and every module an overview. The scenario
  reconciliation ([#119](https://github.com/matheus-sancha/AI-Academy/issues/119)) and the full read
  ([#120](https://github.com/matheus-sancha/AI-Academy/issues/120)) are done, so what remains is publishing; the tenant pass is done (2026-11):
  87 Advanced UI claims on the live surfaces — VS Code and GitHub, Copilot Studio, Power Platform admin,
  flows and prompts, Entra and Purview, Microsoft 365 agents, Snowflake — are `verified tenant=2026-11`, while
  the 50 listed `unknown` blocks and the Azure and Foundry claims (no account) stay open. The lever for a stall was depth per topic, not topic
  count, and the short curated-link form it would have used was never designed or needed
  ([#82](https://github.com/matheus-sancha/AI-Academy/issues/82)).
- **Volatile content is the recurring maintenance load.** Every `volatile`, `tenant` and `unknown`
  block ages out at 6 months and then fails `--strict`. Re-verifying a module is a real task, and
  there are now three levels of them. Once Basic is translated, a re-verified Basic block updates its
  pt-BR file in the same commit.
- **Stale copies.** With files-only distribution, readers can keep working from old copies. Every page
  shows the build date; consider a "the latest version lives at…" note.
- **No practice outside the two builds.** A reader can finish a level without building anything.
  Marking a lesson *Done* means it was read.
