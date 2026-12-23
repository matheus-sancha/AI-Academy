# Maintaining the roadmaps and course

```
pip install -r requirements.txt                 # once: markdown-it-py, python-pptx
python check_links.py basic.md intermediate.md advanced.md
                                                # verify every roadmap link -> link-report-*.tsv (gitignored),
                                                #   and report whether skills_pin has drifted behind upstream
python build.py                                 # roadmaps + course pages + search index + slide decks
python build.py --pdf                           # ... plus roadmap PDFs
python build.py --strict                        # release build: any warning fails the build
python build.py --missing                       # ... and list every topic that has no lesson yet
python source_hash.py FILE...                   # refresh a translation's `source:` hash (see Translations below)
python -m unittest                              # the build's own tests
```

Built files are not committed. They go to `--out DIR`, else the `AI_ACADEMY_OUT` environment variable, else `dist/`.
Point `AI_ACADEMY_OUT` at the shared folder learners open. Everything works when opened straight from disk.

`build.py` never goes online, because the course is opened over `file://`. The one check that needs the network —
whether upstream `copilot-studio-skills` has released past `skills_pin` — lives in `check_links.py`.

## Where content lives

| Source | Built page |
|---|---|
| `_source/<level>.md`: one roadmap per level; these own module and topic ids, titles, flags and links (format at the top of `build.py`) | `<level>.html` |
| `_source/<level>.pt-BR.md`: optional translation of the roadmap | `<level>.pt-BR.html` |
| `_source/course/scenario.md`: the In Company reference scenario, shared by every level | `course/scenario/index.html` |
| `_source/course/scenario.pt-BR.md`: optional translation of the scenario | `course/scenario/index.pt-BR.html` |
| the `index` entry of a language in `UI` (`course.py`): the home page's words; English's is always there | `index.html`, `index.pt-BR.html` |
| `_source/course/<module>/overview.md`: module overview (optional) | `course/<module>/index.html` |
| `_source/course/<module>/overview.pt-BR.md`: optional translation of the overview | `course/<module>/index.pt-BR.html` |
| `_source/course/<module>/<topic-id>.md`: lesson body only; the title and "Go deeper" links come from the roadmap | `course/<module>/<topic-id>.html` |
| `_source/course/<module>/<topic-id>.pt-BR.md`: optional translation of the lesson | `course/<module>/<topic-id>.pt-BR.html` |
| `_source/slides/<deck>.md`: a slide deck (format below) | `slides/<deck>.pptx` |
| `_source/slides/<deck>.pt-BR.md`: its optional translation | `slides/<deck>.pt-BR.pptx` |

Levels are ordered by `order:` in each roadmap's front matter, lowest first. Module ids and topic ids are each unique
across every level; module ids may contain hyphens (`how-copilot-works`), topic ids by convention do not
(`usingagents`). A lesson file must sit in the directory of the module that declares its topic.

A topic flagged `assumed` is a pointer, not a page: it reuses the id of a topic taught in a **lower** level, needs
no lesson, and links to wherever that topic is taught. Pointing at an unknown id, or at the same or a higher level,
fails the build.

Prev/Next stay within a level. A level whose front matter says `continues: yes` hands its last page on to the next
level's roadmap, where that level's assumed knowledge is listed.

The course is documentation only: there are no labs, exercises or environments to ship. Worked examples live inside lessons.

## Translations

Only Basic is translated, into pt-BR (`docs/course-design.md`, *Translation*). A translation (a lesson, an
overview, a roadmap or the scenario) sits next to the English file it translates, with `.pt-BR` before `.md`, and
starts with front matter:

```
---
title: O que é um LLM
source: 3f9a1c07
---
```

- `source` (required): the first 8 hex digits of the SHA-256 of the English file, newlines normalised to LF.
- `title` (optional): replaces the roadmap's title, a lesson's topic title or an overview's module title. With
  no `title`, a lesson or overview takes its title from the translated roadmap, if there is one.
- `intro` (optional, overviews only): replaces the roadmap's one-line module intro.
- A roadmap's translation may also set `subtitle`, `tagline`, `next_label`, `audience` and `card`; its other front
  matter comes from the English roadmap. Its body translates module titles and intros, topic titles and
  descriptions, and link labels, and keeps every module and topic id, flag and link target in the English order,
  or the build fails naming the first difference.
- The scenario's translation starts its body with its own `# ` title, like `scenario.md`.

A translation without its English file is a build error. One with no `source`, or whose `source` no longer
matches the English file, is a warning that names both files, so `--strict` fails until the translation
catches up. The hash covers the English file only: a change to a title or intro in the roadmap is not caught,
so update a translation's `title` or `intro` by hand.

Once the translation is updated, one command records the new hash:

```
python source_hash.py ../_source/course/prompting/anatomy.pt-BR.md
                       sets `source:` to anatomy.md's current hash (adds the front matter if there is none);
                       takes several files, and given an English file prints its hash and changes nothing
```

Every page the build writes shows the EN / pt-BR switch at the right of its header: the home page, the
roadmaps, the scenario, every overview and lesson. A page with a translation links the two versions both ways;
a page without one shows pt-BR unlinked, with the note *Disponível só em inglês*. A pt-BR page uses pt-BR labels
(the `UI` table in `course.py`), and every link on it (header, crumbs, sidebar, lesson list, Prev/Next,
`{{topic:}}` and `{{module:}}` links, a roadmap's lesson links) goes to the pt-BR version of its target where
there is one, and to English otherwise. A translated roadmap or scenario needs no build change: the file's
presence is enough. The home page is built in pt-BR once `UI["pt-BR"]` has an `index` entry with the same keys
as English's. The search index stays English, with each pt-BR lesson, overview and scenario page badged
`· pt-BR`.

## Slide decks

Every build writes each deck in `_source/slides/` to `slides/` in the output folder, next to `index.html`. The home
page's *Slide decks* box links each deck the build wrote, in every language it was written in, and is left out when
there is none. Today there is one, **How to use Copilot**: `slides/copilot-intro.pptx` and
`slides/copilot-intro.pt-BR.pptx`, an introduction to present before pointing people at Basic.

````
---
title: How to use Copilot      the file's title property
level: basic                   the level every `from:` must name a topic or module of
---
# How to use Copilot           the title slide; the lines below it are the subtitle

## What Copilot is             a slide in the Title and Content layout
<!-- from: llm -->             required: the lessons it draws on. Checked against the roadmaps
- A bullet                     "  - " is a sub-bullet; any other line is a paragraph with no bullet

## Copilot in Word: …
<!-- from: wordmake -->
### Before                     exactly two ### headings make it a Comparison slide, one column each
…
### After
…

Notes:                         required on every slide: everything after it is the speaker notes.
Lesson: {{topic:wordmake}}.    **bold**, *italic*, `code`; a {{topic:}} or {{module:}} shows the target's title
````

A deck uses PowerPoint's standard layouts in the plain 16:9 Office theme and fills only their placeholders, with no
position or font set on a slide, so a presenter can apply their own template under *Design* and the text reflows.
Text is sized to fit without autofit having to shrink it; check a long slide by rendering it (LibreOffice:
`soffice --headless --convert-to pdf <deck>.pptx`).

A slide with no notes, a slide other than the title slide with no `from:`, a `from:` naming a topic outside the
deck's level, and an unknown macro all fail the build. A `.pt-BR.md` must keep the English deck's slides, layouts
and `from:` topics, or the build fails.
pt-BR UI labels follow the lessons' rule, pt-BR first with the English in parentheses.

## Lesson syntax

Standard Markdown (tables and fenced code included), plus:

````
## TL;DR                       first heading of every full lesson (rendered as a highlighted box)

> [!TIP]                       callouts: NOTE, TIP, IMPORTANT, WARNING, CAUTION
> Text…

```mermaid                     diagrams (rendered by Mermaid from a CDN)
flowchart LR
  A --> B
```

See {{topic:evalsets}} and the {{module:knowledge-and-rag}} module.
                               a link showing the target's current title. Never write a module or topic
                               id, path or level into prose by hand: these cannot go stale, only fail the
                               build. A target with no lesson yet links to its roadmap entry.

{{topic:hallucination#auditing-an-answer-claim-by-claim}}
                               ... deep-linked to a section of that page. The section is not checked, so
                               keep the heading it names; a target with no lesson yet drops it.

Written against {{skills-version}}. [Download]({{skills-release-url}})
                               the copilot-studio-skills release pinned by `skills_pin`

<!-- volatile verified=2026-09 -->
Anything that changes often: UI click-paths, preview features, pricing.
Learners see it as normal text; the build warns once it's older than 6 months.
<!-- /volatile -->

<!-- verified tenant=2026-09 -->
A claim checked in a live tenant. Learners see it as normal text; the date ages like volatile.
<!-- /verified -->

<!-- unknown since=2026-09 -->
A claim nobody has checked. Learners see it as normal text, with no callout.
The build lists every open one, and warns once it's older than 6 months.
<!-- /unknown -->
````

Every product claim is cited to Microsoft documentation, verified in a tenant, or marked unknown — never left
unmarked in the source. Link macros are not expanded inside code, so the syntax can be shown; the pin macros are, so a command can use
the pinned version. The three markers each go on a line of their own, and `unknown` blocks do not nest. A
translation may put an `unknown` block inside a `verified` one: see [`docs/pt-BR-glossary.md`](../docs/pt-BR-glossary.md),
*Conventions*, the one place that rule lives.

Self-check questions use `<details><summary>…</summary>` so the answer is hidden until the reader
asks for it, and prints expanded. Raw HTML is allowed in lesson Markdown.

Every relative `<a href>` in the built pages is checked after the build; a link to a page that does
not exist is a warning, and fails a `--strict` release build. Only the file is checked, not the `#fragment`.
Links inside inline JavaScript are skipped, and `pdf/` links are only checked with `--pdf`.

Topics with no lesson yet are counted on every build and never fail it, `--strict` included.

Progress is stored in each browser's localStorage under `aiem:<topic-id>` and is shared by roadmap nodes, lessons
and assumed pointers, so a topic keeps its ticks when it moves level — keep topic ids stable. `progress.js` migrates
the old `aiem:<track>:<MODULE>-<topic>` keys once per browser; delete it a release or two after the re-cut ships.
Search covers lessons, overview pages, the scenario and every roadmap topic that doesn't have a lesson yet, each
result badged with its level.
PDF export uses a Playwright headless shell if installed, otherwise Edge/Chrome headless.
