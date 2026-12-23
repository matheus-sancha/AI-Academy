"""Course lessons, overview pages, the scenario page and the search index (called from build.py).

Source layout (see docs/course-design.md):
    _source/course/<MODULE>/overview.md        optional module overview (outcomes, prerequisites)
    _source/course/<MODULE>/overview.pt-BR.md  optional translation (front matter "source: ...", may add "title: ...",
                                               "intro: ..." in place of the roadmap's module title and intro)
    _source/course/<MODULE>/<topic>.md         lesson body; file name = roadmap topic id, title/links come from the roadmap
    _source/course/<MODULE>/<topic>.pt-BR.md   optional translation (front matter "source: ...", may add "title: ...")
    _source/course/scenario.md                 the reference scenario; its H1 is the page title
    _source/course/scenario.pt-BR.md           optional translation (front matter "source: ...")

Every translation's front matter carries `source: <hash>`, source_hash() of the English file it translates.
A missing or stale hash is a warning, so --strict fails until the translation is updated (see source_hash.py).

Markdown extras:
    > [!NOTE] / [!TIP] / [!IMPORTANT] / [!WARNING] / [!CAUTION]   callouts (GitHub syntax)
    ```mermaid                                                       diagrams
    {{topic:<id>}}  {{module:<id>}}     a link to that topic or module, showing its current title. Resolved against
                                        the roadmaps, so a target with no lesson yet links to its roadmap entry.
                                        Not expanded inside code. An unknown id is a build error.
    {{topic:<id>#section}}              ... deep-linked to a section of that page, for a target that has one.
    {{skills-version}}  {{skills-release-url}}   the copilot-studio-skills release the course is pinned to (front
                                        matter `skills_pin` in one roadmap). Expanded everywhere, code included.

Maintenance markers. Dated YYYY-MM; each warns once it is older than STALE_MONTHS:
    <!-- volatile verified=YYYY-MM --> ... <!-- /volatile -->   hidden: click-paths and UI that move
    <!-- verified tenant=YYYY-MM --> ... <!-- /verified -->     hidden: a claim checked in a live tenant
    <!-- unknown since=YYYY-MM --> ... <!-- /unknown -->        SHOWN as a "Not yet verified" callout and listed in the
                                                                build report. Each tag on a line of its own; no nesting.
"""
import datetime, hashlib, html, json, re, shutil, subprocess
from pathlib import Path
from markdown_it import MarkdownIt

LANGS = {"en": "", "pt-BR": ".pt-BR"}  # language -> file suffix
PAGES = ("overview",)  # reserved file names that are not lessons
SCENARIO_HREF = "course/scenario/index.html"  # the running scenario, shared by every level
STALE_MONTHS = 6
SKILLS_REPO = "matheus-sancha/copilot-studio-skills"  # the toolchain Intermediate's guided build hands off to
SKILLS_RELEASE = "https://github.com/{repo}/releases/tag/{tag}"
# Every label a page shows, per language. A language's `index` entry holds the home page's words: index.<lang>.html is
# built once it is there, and every page's EN / pt-BR switch offers it from then on (see Site).
UI = {
    "en": {"deeper": "Go deeper", "prev": "Previous", "next": "Next", "overview": "Module overview",
           "soon": "soon", "onpage": "On this page", "search": "Search the academy…",
           "status": ["Pending", "In progress", "Done", "Skip"], "opt": "Optional", "prev_feat": "Preview feature",
           "lessons": "Lessons", "build": "Built", "roadmap": "{level} roadmap ↗", "home": "Home", "scenario": "Scenario",
           "modules": "Modules with lessons", "lang": "Language", "only_en": "Available only in English",
           "course_footer": "Microsoft products change often — check the linked documentation for current steps. · "
                            "Progress is saved in this browser only.",
           "types": {"doc": "Docs", "video": "Video", "article": "Article", "course": "Course"},
           # roadmap pages
           "progress": "{done} of {total} done", "start": "Start", "section": "Section", "topic": "Topic",
           "assumed": "Assumed", "reset": "Reset progress", "reset_confirm": "Reset all progress for this roadmap?",
           "close": "Close ✕",
           "resources": "Free resources", "read": "Read the full lesson →", "read_in": "Read in English →",
           "soon_lesson": "Full lesson — coming soon.", "taught_in": "Taught in {level}", "handbook": "Topic Handbook",
           "handbook_stats": "{sections} sections · {topics} topics · links verified {date}",
           "roadmap_footer": "Links verified {date}. Microsoft products change often — check the linked documentation "
                             "for the latest details. <span class=\"noprint\">Progress is saved in this browser "
                             "only.</span> Not affiliated with roadmap.sh or Microsoft.",
           "index": {
               "kicker": "Team learning program",
               "lede": "{count} roadmaps for building with LLMs and agents on Microsoft 365 Copilot, Copilot Studio, "
                       "Power Platform, GitHub Copilot, VS Code, Microsoft Foundry and Snowflake.",
               "count": ["One", "Two", "Three", "Four", "Five"],
               "level": "Level {n}", "sections": "{n} sections", "topics": "{n} topics", "done": "{n} done",
               "open": "Open roadmap",
               "how": "<h3>How to use it</h3><ul><li>Click any topic to see what it is and the best free resources.</li>"
                      "<li>Mark topics as <b>In progress</b>, <b>Done</b> or <b>Skip</b>. Progress is saved in this "
                      "browser.</li><li>Dashed topics are optional; <b>Preview</b> marks features not yet generally "
                      "available.</li></ul>",
               "sources": "<h3>Sources</h3><p>Microsoft Learn documentation and training, the Microsoft Learn and "
                          "Matthew Devaney YouTube channels, Snowflake documentation, and official GitHub, VS Code and "
                          "MCP docs. Every link was checked on {verified}.</p>",
               "decks": "<h3>Slide decks</h3><p>PowerPoint decks with speaker notes, to introduce a level to a team "
                        "before people start it. To use your own template, pick it under <i>Design</i> in "
                        "PowerPoint.</p>",
               "before": " (before {level})",
               "opening": "<h3>Opening from SharePoint / Teams</h3><p>Sync the <code>ai-academy</code> folder with "
                          "OneDrive (or download it), then open <code>index.html</code> in Edge or Chrome. All pages "
                          "work offline except the external resource links.</p>",
               "footer": "AI Engineering on Microsoft · links verified {verified} · not affiliated with roadmap.sh or "
                         "Microsoft"}},
    "pt-BR": {"deeper": "Para se aprofundar", "prev": "Anterior", "next": "Próximo", "overview": "Visão geral do módulo",
              "soon": "em breve", "onpage": "Nesta página",
              "search": "Pesquisar na academia…", "status": ["Pendente", "Em andamento", "Concluído", "Pular"],
              "opt": "Opcional", "prev_feat": "Recurso em preview", "lessons": "Lições",
              "build": "Gerado em", "roadmap": "Mapa do curso {level} ↗", "home": "Início", "scenario": "Cenário",
              "modules": "Módulos com lições", "lang": "Idioma", "only_en": "Disponível só em inglês",
              "course_footer": "Os produtos Microsoft mudam com frequência — confira a documentação indicada para os "
                               "passos atuais. · O progresso fica salvo só neste navegador.",
              "types": {"doc": "Documentação", "video": "Vídeo", "article": "Artigo", "course": "Curso"},
              "progress": "{done} de {total} concluídos", "start": "Comece aqui", "section": "Seção",
              "topic": "Tópico", "assumed": "Pressuposto", "reset": "Redefinir progresso",
              "reset_confirm": "Redefinir todo o progresso deste mapa do curso?", "close": "Fechar ✕",
              "resources": "Recursos gratuitos", "read": "Ler a lição completa →", "read_in": "Ler em português →",
              "soon_lesson": "Lição completa — em breve.", "taught_in": "Ensinado no nível {level}",
              "handbook": "Guia de tópicos",
              "handbook_stats": "{sections} seções · {topics} tópicos · links verificados em {date}",
              "roadmap_footer": "Links verificados em {date}. Os produtos Microsoft mudam com frequência — confira a "
                                "documentação indicada para os detalhes mais recentes. <span class=\"noprint\">O "
                                "progresso fica salvo só neste navegador.</span> Sem afiliação com roadmap.sh ou "
                                "Microsoft.",
              "index": {
                  "kicker": "Programa de aprendizado para equipes",
                  "lede": "{count} mapas do curso para construir com LLMs e agentes no Microsoft 365 Copilot, no "
                          "Copilot Studio, no Power Platform, no GitHub Copilot, no VS Code, no Microsoft Foundry e "
                          "no Snowflake.",
                  "count": ["Um", "Dois", "Três", "Quatro", "Cinco"],
                  "level": "Nível {n}", "sections": "{n} seções", "topics": "{n} tópicos", "done": "{n} concluídos",
                  "open": "Abrir o mapa do curso",
                  "how": "<h3>Como usar</h3><ul><li>Clique em qualquer tópico para ver o que ele é e os melhores "
                         "recursos gratuitos.</li><li>Marque os tópicos como <b>Em andamento</b>, <b>Concluído</b> ou "
                         "<b>Pular</b>. O progresso fica salvo neste navegador.</li><li>Os tópicos tracejados são "
                         "opcionais; <b>Preview</b> marca recursos que ainda não estão disponíveis para todos.</li>"
                         "</ul>",
                  "sources": "<h3>Fontes</h3><p>A documentação e os treinamentos do Microsoft Learn, os canais do "
                             "YouTube Microsoft Learn e Matthew Devaney, a documentação do Snowflake e a documentação "
                             "oficial do GitHub, do VS Code e do MCP. Todos os links foram verificados em {verified}."
                             "</p>",
                  "decks": "<h3>Apresentações de slides</h3><p>Apresentações do PowerPoint com anotações do orador, "
                           "para apresentar um nível a uma equipe antes de as pessoas começarem. Para usar o seu "
                           "próprio modelo, escolha-o em <i>Design</i> no PowerPoint.</p>",
                  "before": " (antes do nível {level})",
                  "opening": "<h3>Abrindo pelo SharePoint / Teams</h3><p>Sincronize a pasta <code>ai-academy</code> "
                             "com o OneDrive (ou baixe-a) e abra <code>index.html</code> no Edge ou no Chrome. Todas "
                             "as páginas funcionam offline, exceto os links para recursos externos.</p>",
                  "footer": "AI Engineering on Microsoft · links verificados em {verified} · sem afiliação com "
                            "roadmap.sh ou Microsoft"}},
}
CALLOUT = {"NOTE": "Note", "TIP": "Tip", "IMPORTANT": "Important", "WARNING": "Warning", "CAUTION": "Caution",
           "UNKNOWN": "Not yet verified"}
MARKER = re.compile(r"<!--\s*(/?)(volatile|verified|unknown)(?:\s+(\w+)=(\S+))?\s*-->")
MARKER_DATE = {"volatile": "verified", "verified": "tenant", "unknown": "since"}  # the date attribute each one needs
MERMAID_TAG = ('<script src="https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js"></script>'
               '<script>mermaid.initialize({startOnLoad:true});</script>')
BUILD_DIR = Path(__file__).resolve().parent


class Report:
    """Errors fail the build; warnings fail only --strict; missing lessons and open unknowns are counted, never fail."""
    def __init__(self): self.warnings, self.errors, self.missing, self.unknowns = [], [], [], []
    def warn(self, msg): self.warnings.append(msg)
    def error(self, msg): self.errors.append(msg)


def label(level):
    """The reader-facing name of a level: its roadmap id, capitalised."""
    return level.capitalize()


def level_nav(levels, site, lang="en", prefix=""):
    return "".join(f'<a href="{prefix}{site.href(f"{lvl}.html", lang)}">{label(lvl)}</a>' for lvl in levels)


class Site:
    """Every page the build writes, by its English root-relative href, and the languages it is written in.

    A page's version in another language sits next to it with the language before `.html`: `basic.html` ->
    `basic.pt-BR.html`, `course/mod/index.html` -> `course/mod/index.pt-BR.html`. Every link the build writes goes
    through href(), so a page in one language links to that language's version of a target wherever it exists, and
    to English otherwise. Built after discover() and the roadmap translations."""
    def __init__(self, levels, root, roadmaps):
        """roadmaps: {level: {lang: front matter}} for each language that level's roadmap page is written in."""
        self.roadmaps = roadmaps
        self.pages = {"index.html": [lang for lang in LANGS if "index" in UI[lang]]}
        self.pages.update({f"{lvl}.html": list(roadmaps[lvl]) for lvl in levels})
        if scenario := scenario_sources(root):
            self.pages[SCENARIO_HREF] = list(scenario)
        for s in (s for secs in levels.values() for s in secs):
            if has_course(s):
                self.pages[f"course/{s['id']}/index.html"] = list(s["overviews"] or {"en": None})
            self.pages.update({lesson_href(t): list(t["sources"]) for t in s["topics"] if t["sources"]})

    def langs(self, href):
        """The languages the page at href is written in; ["en"] for a page the build doesn't know."""
        return self.pages.get(href.partition("#")[0], ["en"])

    def href(self, href, lang):
        """href's version in lang if the build writes one, else href itself."""
        base, hash_, frag = href.partition("#")
        if lang == "en" or lang not in self.pages.get(base, ()):
            return href
        return f"{base.removesuffix('.html')}{LANGS[lang]}.html{hash_}{frag}"

    def roadmap(self, level, lang):
        """The front matter of the level's roadmap in lang, or the English one where it isn't translated."""
        return self.roadmaps[level].get(lang, self.roadmaps[level]["en"])


def lang_switch(site, href, lang, prefix=""):
    """The EN / pt-BR switch every page shows in its header. Each language the page is written in is a link; any
    other is shown but not linked, with a note, in that language, that the page exists only in English."""
    have, options, notes = site.langs(href), [], []
    for l in LANGS:
        name = "EN" if l == "en" else l
        if l in have:
            current = ' aria-current="page"' if l == lang else ""
            options.append(f'<a href="{prefix}{site.href(href, l)}"{current}>{name}</a>')
        else:
            options.append(f'<span class="off" lang="{l}">{name}</span>')
            notes.append(f'<small lang="{l}">{UI[l]["only_en"]}</small>')
    return (f'<nav class="lang" aria-label="{UI[lang]["lang"]}"><span class="opts">{"".join(options)}</span>'
            f'{"".join(notes)}</nav>')


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def markdown():
    md = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
    fence = md.renderer.rules["fence"]
    def render_fence(renderer, tokens, i, options, env):
        if tokens[i].info.strip() == "mermaid":
            env["mermaid"] = True
            return f'<pre class="mermaid">{html.escape(tokens[i].content)}</pre>\n'
        return fence(tokens, i, options, env)
    md.add_render_rule("fence", render_fence)
    return md

MD = markdown()


def markers(text, where, report):
    """Check the maintenance markers, strip the hidden ones and turn each unknown block into a callout."""
    today, stack, out = datetime.date.today(), [], []
    for n, line in enumerate(text.splitlines(), 1):
        found = list(MARKER.finditer(line))
        for m in found:
            close, kind, attr, value = m[1], m[2], m[3], m[4]
            if kind == "unknown" and line.strip() != m[0]:
                report.error(f"{where}:{n}: <!-- {close}unknown --> must be on a line of its own")
            if close:
                if stack and stack[-1] == kind: stack.pop()
                else: report.error(f"{where}:{n}: <!-- /{kind} --> without a matching opening tag")
                continue
            if kind == "unknown" and "unknown" in stack:
                report.error(f"{where}:{n}: unknown blocks cannot nest")
            stack.append(kind)
            want = MARKER_DATE[kind]
            try:
                if attr != want: raise ValueError
                y, mo = map(int, value.split("-"))
            except (ValueError, AttributeError):
                report.error(f"{where}:{n}: {kind} tag needs {want}=YYYY-MM"); continue
            if kind == "unknown": report.unknowns.append((value, f"{where}:{n}"))
            if (today.year - y) * 12 + today.month - mo > STALE_MONTHS:
                report.warn(f"{where}:{n}: {kind} block {want} {value} is older than {STALE_MONTHS} months")
        if any(m[2] == "unknown" and not m[1] for m in found):
            out.append("> [!UNKNOWN]")
        elif any(m[2] == "unknown" and m[1] for m in found):
            out.append("")  # ends the callout's blockquote
        elif "unknown" in stack:
            out.append("> " + MARKER.sub("", line))
        else:
            out.append(MARKER.sub("", line))
    for kind in stack:
        report.error(f"{where}: unclosed <!-- {kind} --> block")
    return "\n".join(out)


def render(text, where, report, refs=None, lang="en"):
    """Markdown -> (html, headings, uses_mermaid). Expands {{...}} macros when given refs, linking a page in lang to
    the lang version of each target that has one, and applies markers()."""
    if refs: text = refs.expand_values(text, where, report)
    text = markers(text, where, report)

    env = {}
    tokens = MD.parse(text, env)
    headings, used = [], set()
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open" and tok.tag in ("h2", "h3"):
            title = refs.plain_titles(tokens[i + 1].content) if refs else tokens[i + 1].content
            hid = base = slug(title) or "section"
            k = 2
            while hid in used: hid, k = f"{base}-{k}", k + 1
            used.add(hid); tok.attrSet("id", hid)
            if tok.tag == "h2": headings.append((hid, title))
    out = MD.renderer.render(tokens, MD.options, env)
    out = re.sub(r"<blockquote>\s*<p>\[!(" + "|".join(CALLOUT) + r")\]\s*",
                 lambda m: f'<blockquote class="callout {m[1].lower()}"><p><strong class="callout-title">{CALLOUT[m[1]]}</strong><br>',
                 out)
    if refs: out = refs.expand_links(out, where, report, lang)
    return out, headings, bool(env.get("mermaid"))


class Refs:
    """Resolves the {{...}} macros in lesson prose against the parsed roadmaps. Built after discover()."""
    MACRO = re.compile(r"\{\{([a-z][a-z-]*)(?::([^{}\s]+))?\}\}")
    CODE = re.compile(r"(<pre\b[\s\S]*?</pre>|<code\b[\s\S]*?</code>)")

    def __init__(self, levels, metas, site=None):
        self.site = site
        self.topics = {t["id"]: (lvl, t) for lvl, secs in levels.items() for s in secs for t in s["topics"] if not t["assumed"]}
        self.modules = {s["id"]: (lvl, s) for lvl, secs in levels.items() for s in secs}
        self.pins = {m["skills_pin"] for m in metas.values() if m.get("skills_pin")}
        self.pin = next(iter(self.pins)) if len(self.pins) == 1 else None

    def target(self, kind, ref, lang="en"):
        """(title, root-relative href) for a topic or module id, or None if there is no such thing.

        The id may carry a `#section` suffix, which is appended to the href when the target has a page
        of its own. A target with no page yet falls back to its roadmap entry, whose anchor is the id,
        so the section is dropped rather than producing a second fragment. Given a lang (and a Site), the href
        and title are those of the target's lang version where there is one."""
        ref, _, frag = ref.partition("#")
        frag = f"#{frag}" if frag else ""
        if kind == "topic" and ref in self.topics:
            lvl, t = self.topics[ref]
            title, href = t["title"], lesson_href(t) + frag if "en" in t["sources"] else f"{lvl}.html#{ref}"
        elif kind == "module" and ref in self.modules:
            lvl, t = self.modules[ref]
            title, href = t["title"], f"course/{ref}/index.html{frag}" if has_course(t) else f"{lvl}.html#{ref}"
        else:
            return None
        if lang == "en" or not self.site:
            return title, href
        return link_title(t, lang, self.site.langs(href)), self.site.href(href, lang)

    def expand_values(self, text, where, report):
        """Before markdown: the pinned-version macros, which may sit inside a URL or a code block."""
        def sub(m):
            if m[1] not in ("skills-version", "skills-release-url") or m[2] is not None:
                return m[0]  # a link macro: expand_links() handles it after markdown
            if not self.pin:
                if not self.pins:  # several differing pins are reported once, by validate()
                    report.error(f"{where}: {m[0]} is used, but no roadmap declares skills_pin")
                return m[0]
            return self.pin if m[1] == "skills-version" else SKILLS_RELEASE.format(repo=SKILLS_REPO, tag=self.pin)
        return self.MACRO.sub(sub, text)

    def expand_links(self, markup, where, report, lang="en"):
        """After markdown: {{topic:}} and {{module:}} become links. Code is left alone, so the syntax can be shown."""
        def sub(m):
            if m[1] in ("topic", "module") and m[2]:
                if hit := self.target(m[1], m[2], lang):
                    return f'<a class="xref" href="../../{hit[1]}">{html.escape(hit[0])}</a>'
                report.error(f"{where}: {m[0]} names no {m[1]} in any roadmap")
            elif m[1] not in ("skills-version", "skills-release-url"):  # left unexpanded only when already reported
                report.error(f"{where}: unknown macro {m[0]}")
            return m[0]
        parts = self.CODE.split(markup)
        return "".join(p if i % 2 else self.MACRO.sub(sub, p) for i, p in enumerate(parts))

    def plain_titles(self, text):
        """A heading's text with its link macros reduced to the target's title, for the TOC and the anchor."""
        return self.MACRO.sub(lambda m: (self.target(m[1], m[2]) or (m[0],))[0], text)


def front_matter(text):
    if m := re.match(r"---\n(.*?)\n---\n(.*)", text, re.S):
        return dict(l.split(": ", 1) for l in m[1].splitlines() if ": " in l), m[2]
    return {}, text


def plain(markup):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup))).strip()


def validate(levels, metas, report):
    """The roadmap invariants (docs/course-design.md), checked on the parsed model before any lesson is read.

    levels is ordered lowest first. Module ids and real topic ids are each globally unique; an `assumed` topic
    reuses the id of a real topic taught in a lower level, which is how it resolves with no target written."""
    order, modules, real = list(levels), {}, {}
    for lvl, secs in levels.items():
        for s in secs:
            if s["id"] in modules:
                report.error(f"module id '{s['id']}' is used in both {modules[s['id']]} and {lvl}")
            modules.setdefault(s["id"], lvl)
            for t in s["topics"]:
                if t["id"] in PAGES:
                    report.error(f"{lvl}/{s['id']}: topic id '{t['id']}' collides with a reserved course page name")
                if t["assumed"]: continue
                if t["id"] in real:
                    report.error(f"topic id '{t['id']}' is used in both {real[t['id']][1]} and {lvl}/{s['id']}")
                real.setdefault(t["id"], (lvl, f"{lvl}/{s['id']}"))
    for lvl, secs in levels.items():
        seen = {}  # one roadmap page: every module and topic id there is an HTML id and a drawer key
        for s in secs:
            for kind, ref in [("module", s["id"])] + [("assumed" if t["assumed"] else "topic", t["id"]) for t in s["topics"]]:
                # module/module and topic/topic are caught globally above, topic/assumed by the level check below
                if ref in seen and ({kind, seen[ref]} in ({"module", "topic"}, {"module", "assumed"})
                                    or kind == seen[ref] == "assumed"):
                    report.error(f"{lvl}: id '{ref}' is used twice on one roadmap page ({seen[ref]} and {kind})")
                seen.setdefault(ref, kind)
            for t in s["topics"]:
                if not t["assumed"]: continue
                if t["id"] not in real:
                    report.error(f"{lvl}/{s['id']}: assumed topic '{t['id']}' is not taught in any level")
                elif order.index(real[t["id"]][0]) >= order.index(lvl):
                    report.error(f"{lvl}/{s['id']}: assumed topic '{t['id']}' is taught in {real[t['id']][0]}, "
                                 f"which is not below {lvl}")
    pins = {lvl: m["skills_pin"] for lvl, m in metas.items() if m.get("skills_pin")}
    if len(set(pins.values())) > 1:
        report.error(f"skills_pin differs between roadmaps: {pins}")
    if order and metas[order[-1]].get("continues") == "yes":
        report.error(f"{order[-1]}: 'continues: yes' on the last level, which has nothing to continue into")


def discover(levels, root, report):
    """Attach course pages to roadmap modules/topics and validate the source tree."""
    course_dir = root / "_source" / "course"
    sections = {}
    # Walk every module, not a dict keyed by id: a duplicate id is validate()'s error to report, not a crash here.
    for lvl, s in ((lvl, s) for lvl, secs in levels.items() for s in secs):
        sections.setdefault(s["id"], (lvl, s))
        s["level"], s_id = lvl, s["id"]
        sdir = course_dir / s_id
        s["overviews"] = {lang: sdir / f"overview{suf}.md" for lang, suf in LANGS.items()
                          if (sdir / f"overview{suf}.md").exists()}
        if s["overviews"] and "en" not in s["overviews"]:
            report.error(f"{s_id}/overview: translation without the English overview")
        s["titles"], s["intros"] = own_words(s["overviews"], "title"), own_words(s["overviews"], "intro")
        for t in s["topics"]:
            t["sources"] = {} if t["assumed"] else {lang: sdir / f"{t['id']}{suf}.md" for lang, suf in LANGS.items()
                                                    if (sdir / f"{t['id']}{suf}.md").exists()}
            t["titles"] = own_words(t["sources"], "title")
            if t["assumed"]: continue  # a pointer to a lower level, never a page
            if t["sources"] and "en" not in t["sources"]:
                report.error(f"{s_id}/{t['id']}: translation without the English lesson")
            elif not t["sources"]:
                report.missing.append(f"{s_id}/{t['id']}")
    for sdir in sorted(p for p in course_dir.glob("*") if p.is_dir()):
        if sdir.name not in sections:
            report.error(f"_source/course/{sdir.name}: no roadmap module with that id"); continue
        s = sections[sdir.name][1]
        known = {f"{name}{suf}.md" for name in ["overview"] + [t["id"] for t in s["topics"] if not t["assumed"]]
                 for suf in LANGS.values()}
        for f in sorted(sdir.glob("*.md")):
            if f.name not in known:
                report.error(f"_source/course/{sdir.name}/{f.name}: orphan lesson (no topic with that id in module {sdir.name})")
    scenario = scenario_sources(root)
    if scenario and "en" not in scenario:
        report.error("_source/course/scenario: translation without the English scenario.md")
    link_assumed(levels)
    check_sources([s["overviews"] for _, s in sections.values()] +
                  [t["sources"] for _, s in sections.values() for t in s["topics"]] + [scenario], root, report)


def own_words(sources, key):
    """{lang: value} of a front matter key each translation sets itself, such as its `title:`."""
    found = {}
    for lang, path in sources.items():
        if lang != "en" and (value := front_matter(path.read_text(encoding="utf-8"))[0].get(key)):
            found[lang] = value
    return found


def scenario_sources(root):
    """{lang: path} of the scenario and its translations, scenario.<lang>.md beside it; {} if there is no scenario."""
    base = root / "_source" / "course"
    return {lang: base / f"scenario{suf}.md" for lang, suf in LANGS.items() if (base / f"scenario{suf}.md").exists()}


def link_title(x, lang, langs):
    """The title a link to topic or module x shows on a page in lang: that of the version the link leads to,
    which is the lang version when langs, the languages the target is written in, include it."""
    return x["titles"].get(lang, x["title"]) if lang in langs else x["title"]


def source_hash(path):
    """The short hash a translation records as `source:`: the English file's text, newlines normalised."""
    return hashlib.sha256(Path(path).read_text(encoding="utf-8").encode("utf-8")).hexdigest()[:8]


def english_of(path):
    """The English file a translation translates (`x.pt-BR.md` -> `x.md`), or None for an English file."""
    path = Path(path)
    for suf in LANGS.values():
        if suf and path.name.endswith(f"{suf}.md"):
            return path.with_name(path.name[:-len(f"{suf}.md")] + ".md")
    return None


def check_sources(pages, root, report):
    """Warn for every translation whose `source:` hash is missing or no longer matches its English file.

    pages: one {lang: path} dict per lesson or overview. A translation without its English file is discover()'s error."""
    rel = lambda p: p.relative_to(root).as_posix()
    for sources in pages:
        for lang, path in sources.items():
            if lang == "en" or "en" not in sources: continue
            en, have = sources["en"], front_matter(path.read_text(encoding="utf-8"))[0].get("source")
            fix = f"run `python _build/source_hash.py {rel(path)}`"
            if not have:
                report.warn(f"{rel(path)}: no `source:` hash of {rel(en)} in its front matter; {fix}")
            elif have.strip() != source_hash(en):
                report.warn(f"{rel(path)}: {rel(en)} changed since it was translated (source {have.strip()}, "
                            f"now {source_hash(en)}); update the translation, then {fix}")


def link_assumed(levels):
    """Point each assumed topic at the real one: its lesson if written, else its node on the lower level's roadmap."""
    real = {t["id"]: (lvl, t) for lvl, secs in levels.items() for s in secs for t in s["topics"] if not t["assumed"]}
    for secs in levels.values():
        for s in secs:
            for t in s["topics"]:
                if t["assumed"] and t["id"] in real:
                    lvl, target = real[t["id"]]
                    t["taught"] = lvl
                    t["target"] = lesson_href(target) if "en" in target["sources"] else f"{lvl}.html#{t['id']}"


def lesson_href(t, lang="en"):
    return f"course/{t['module']}/{t['id']}{LANGS[lang]}.html"


def sequence(sections):
    """Reading order within a level: module overview -> lessons, module by module."""
    pages = []
    for s in sections:
        if not has_course(s): continue
        pages.append(("overview", s, None))
        pages += [("lesson", s, t) for t in s["topics"] if t["sources"]]
    return pages


def has_course(s):
    return bool(s["overviews"] or any(t["sources"] for t in s["topics"]))


def page_href(page, lang="en"):
    kind, s, t = page
    return f"course/{s['id']}/index{LANGS[lang]}.html" if kind == "overview" else lesson_href(t, lang)


def page_title(page, lang, site):
    """The title a link to page shows on a page in lang: that of the version the link leads to."""
    kind, s, t = page
    if kind == "overview":
        return f"{s['num']} · {UI[lang if lang in site.langs(page_href(page)) else 'en']['overview']}"
    return link_title(t, lang, t["sources"])


def topic_link(t, lang, site):
    """(href, title) of the page a module's topic links to from a page in lang, or None for a lesson not written yet:
    its lesson, or for an assumed topic the lesson (or roadmap entry) of the level that teaches it."""
    href = t.get("target") or (lesson_href(t) if t["sources"] else None)
    return href and (site.href(href, lang), link_title(t, lang, site.langs(href)))


def sidebar(s, active, lang, site):
    ui, items = UI[lang], []
    def item(href, label, cls="", data_id=""):
        cur = ' aria-current="page"' if href == active else ""
        did = f' data-id="{data_id}"' if data_id else ""
        return f'<li><a class="{cls}" href="../../{href}"{cur}{did}>{label}</a></li>'
    items.append(item(site.href(f"course/{s['id']}/index.html", lang), ui["overview"], "overview"))
    for t in s["topics"]:
        if link := topic_link(t, lang, site):
            name = html.escape(link[1])
            if t.get("target"):
                items.append(item(link[0], f'{name} <em>{label(t["taught"])}</em>', "lesson assumed", t["id"]))
            else:
                items.append(item(link[0], name, "lesson" + (" opt" if t["opt"] else ""), t["id"]))
        else:
            items.append(f'<li><span class="soon">{html.escape(t["title"])} <em>{ui["soon"]}</em></span></li>')
    title = link_title(s, lang, site.langs(f"course/{s['id']}/index.html"))
    return (f'<div class="side-kicker">{s["id"]}</div><div class="side-title">{html.escape(title)}</div>'
            f'<ul class="side-list">{"".join(items)}</ul>')


def scenario_sidebar(levels, lang, site):
    """The scenario page sits outside the modules, so its sidebar lists the modules instead, grouped by level."""
    ui, groups = UI[lang], []
    for lvl, sections in levels.items():
        items = []
        for s in (s for s in sections if has_course(s)):
            href = f"course/{s['id']}/index.html"
            items.append(f'<li><a href="../../{site.href(href, lang)}">{s["num"]} · '
                         f'{html.escape(link_title(s, lang, site.langs(href)))}</a></li>')
        if items:
            groups.append(f'<div class="side-kicker">{label(lvl)}</div><ul class="side-list">{"".join(items)}</ul>')
    return f'<div class="side-kicker">{ui["scenario"]}</div><div class="side-title">In Company</div>' + "".join(groups)


def crumbs(*parts):
    """parts: (href, label) for a link, or (None, label) for the current page."""
    out = []
    for href, label in parts:
        if out:
            out.append("<span>›</span>")
        out.append(f'<a href="{href}">{label}</a>' if href else f"<span>{label}</span>")
    return "".join(out)


def check_internal_links(out, report, want_pdf):
    """Every relative link in a built page must point at a file that exists.

    Only <a href> targets are checked, and only ones that look like paths a browser would follow:
    the roadmap pages carry inline JavaScript that builds hrefs at runtime, and those are skipped.
    """
    href = re.compile(r'<a\b[^>]*?\bhref="([^"\'+]+?)"', re.I)
    for page in sorted(out.rglob("*.html")):
        for link in href.findall(page.read_text(encoding="utf-8")):
            target = link.split("#")[0].split("?")[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "javascript:", "/")):
                continue
            if target.startswith("pdf/") and not want_pdf:
                continue  # built only with --pdf
            if not (page.parent / target).resolve().exists():
                report.warn(f"{page.relative_to(out).as_posix()}: broken link to {link}")


def build_scenario(levels, refs, root, out, template, stamp, report, site):
    """Render _source/course/scenario.md at course/scenario/index.html, and each translation scenario.<lang>.md at
    course/scenario/index.<lang>.html. Returns their search index entries."""
    entries = []
    for lang, src in scenario_sources(root).items():
        if "en" not in site.langs(SCENARIO_HREF):
            break  # a translation without the English scenario: discover()'s error
        ui, href = UI[lang], site.href(SCENARIO_HREF, lang)
        _, body = front_matter(src.read_text(encoding="utf-8"))
        title = ui["scenario"]
        if m := re.match(r"#\s+(.+)\n", body):  # the H1 becomes the page title
            title, body = m[1].strip(), body[m.end():]
        content, headings, mermaid = render(body, src.relative_to(root).as_posix(), report, refs, lang)
        toc = "".join(f'<li><a href="#{hid}">{html.escape(h)}</a></li>' for hid, h in headings)
        write_page(out, href, template, **chrome(levels, site, SCENARIO_HREF, lang),
            TITLE=html.escape(title),
            CRUMBS=crumbs((f"../../{site.href('index.html', lang)}", ui["home"]), (None, ui["scenario"])),
            PILLS="", STATUS="", CONTENT=content, DEEPER="",
            SIDEBAR=scenario_sidebar(levels, lang, site),
            TOC=f'<div class="toc-title">{ui["onpage"]}</div><ul>{toc}</ul>' if toc else "",
            PREV="<span></span>", NEXT="<span></span>", STAMP=f'{ui["build"]} {stamp}',
            MERMAID=MERMAID_TAG if mermaid else "")
        entries.append({"t": title, "s": ui["scenario"], "u": href,
                        "k": "scenario" if lang == "en" else f"scenario · {lang}", "x": plain(content)[:12000]})
    return entries


def chrome(levels, site, href, lang):
    """The template values every course page in lang shares: its header, with the language switch, and footer."""
    ui = UI[lang]
    return {"LANG": lang, "HOME_HREF": f"../../{site.href('index.html', lang)}", "HOME": ui["home"],
            "LEVEL_NAV": level_nav(levels, site, lang, "../../"), "SWITCH": lang_switch(site, href, lang, "../../"),
            "SEARCH_PLACEHOLDER": ui["search"], "FOOTER": ui["course_footer"]}


def write_page(out, rel, template, **v):
    page = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: v.get(m[1], m[0]), template)  # one pass: content may contain {{...}}
    target = out / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")


def git_sha(root):
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=root, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def build(levels, metas, root, out, report, site):
    """Render every course page and write the search index. Returns pages built.

    levels is ordered lowest first. Prev/Next stay inside a level, except that a level whose front matter says
    `continues: yes` hands its last page on to the next level's roadmap, where that level's assumed knowledge sits.
    A page in another language links to that language's version of every target that has one (see Site)."""
    template = (BUILD_DIR / "lesson_template.html").read_text(encoding="utf-8")
    stamp = f"{datetime.date.today().isoformat()}" + (f" · {git_sha(root)}" if git_sha(root) else "")
    refs, order = Refs(levels, metas, site), list(levels)
    index, built = [], 0
    for i, (lvl, sections) in enumerate(levels.items()):
        seq = sequence(sections)
        onward = order[i + 1] if metas[lvl].get("continues") == "yes" and i + 1 < len(order) else None
        for n, page in enumerate(seq):
            kind, s, t = page
            prev_p, next_p = (seq[n - 1] if n else None), (seq[n + 1] if n + 1 < len(seq) else None)
            langs = t["sources"] if kind == "lesson" else s["overviews"] or {"en": None}
            for lang, src in langs.items():
                ui = UI[lang]
                href = page_href(page, lang)
                pills, deeper, toc_extra, status_id = "", "", "", ""
                meta, body = front_matter(src.read_text(encoding="utf-8")) if src else ({}, "")
                where = src.relative_to(root).as_posix() if src else f"{s['id']} intro"
                if kind == "lesson":
                    title = link_title(t, lang, langs)
                    if lang == "en" and not t["opt"] and not re.search(r"^## TL;DR", body, re.M):
                        report.warn(f"{where}: full lesson should start with '## TL;DR'")
                    pills = ((f'<span class="pill opt">{ui["opt"]}</span>' if t["opt"] else "") +
                             (f'<span class="pill prev">{ui["prev_feat"]}</span>' if t["prev"] else ""))
                    if t["links"]:
                        deeper = (f'<section class="deeper"><h2 id="go-deeper">{ui["deeper"]}</h2><ul>' + "".join(
                            f'<li><a href="{html.escape(l["url"])}" target="_blank" rel="noopener">'
                            f'<span class="pill {l["type"]}">{ui["types"][l["type"]]}</span>{html.escape(l["label"])}</a></li>'
                            for l in t["links"]) + "</ul></section>")
                        toc_extra = f'<li><a href="#go-deeper">{ui["deeper"]}</a></li>'
                    status_id = t["id"]
                else:
                    title = link_title(s, lang, langs)
                    body = f"{s['intros'].get(lang, s['intro'])}\n\n{body}"
                content, headings, mermaid = render(body, where, report, refs, lang)
                if kind == "overview":
                    content += (f'<h2 id="lessons">{ui["lessons"]}</h2><ol class="module-lessons">' + "".join(
                        module_item(x, lang, site) for x in s["topics"]) + "</ol>")
                    headings.append(("lessons", ui["lessons"]))
                toc = "".join(f'<li><a href="#{hid}">{html.escape(h)}</a></li>' for hid, h in headings) + toc_extra
                status = ""
                if status_id:
                    status = (f'<select id="status" data-id="{status_id}" aria-label="Status">' + "".join(
                        f'<option value="{v}">{name}</option>' for v, name in zip(("", "progress", "done", "skip"), ui["status"])) + "</select>")
                def nav_link(p, cls, text):
                    return (f'<a class="btn {cls}" href="../../{site.href(page_href(p), lang)}"><small>{text}</small>'
                            f'{html.escape(page_title(p, lang, site))}</a>' if p else "<span></span>")
                if next_p or not onward:
                    nxt = nav_link(next_p, "next", ui["next"] + " →")
                else:  # the last page of a level that continues: on to the next level's roadmap
                    nxt = (f'<a class="btn next seam" href="../../{site.href(f"{onward}.html", lang)}">'
                           f'<small>{ui["next"]} →</small>'
                           f'{html.escape(site.roadmap(onward, lang).get("subtitle", label(onward)))}</a>')
                overview, roadmap = f"course/{s['id']}/index.html", site.href(f"{lvl}.html", lang)
                write_page(out, href, template, **chrome(levels, site, page_href(page), lang),
                    TITLE=html.escape(title),
                    CRUMBS=crumbs((f"../../{roadmap}", label(lvl)),
                                  (f"../../{site.href(overview, lang)}",
                                   f'{s["num"]} · {html.escape(link_title(s, lang, site.langs(overview)))}'),
                                  (f"../../{roadmap}#{status_id or s['id']}", ui["roadmap"].format(level=label(lvl)))),
                    PILLS=pills, STATUS=status,
                    CONTENT=content, DEEPER=deeper, SIDEBAR=sidebar(s, href, lang, site),
                    TOC=(f'<div class="toc-title">{ui["onpage"]}</div><ul>{toc}</ul>' if toc else ""),
                    PREV=nav_link(prev_p, "prev", "← " + ui["prev"]), NEXT=nxt,
                    STAMP=f'{ui["build"]} {stamp}', MERMAID=MERMAID_TAG if mermaid else "")
                index.append({"t": title, "s": f"{s['num']} · {s['title']}", "l": label(lvl), "u": href,
                              "k": kind if lang == "en" else f"{kind} · {lang}", "x": plain(content)[:12000]})
                built += 1
        for s in sections:
            for t in s["topics"]:
                if not t["sources"] and not t["assumed"]:
                    index.append({"t": t["title"], "s": f"{s['num']} · {s['title']}", "l": label(lvl),
                                  "u": f"{lvl}.html#{t['id']}", "k": "roadmap", "x": plain(t["html"])})
    entries = build_scenario(levels, refs, root, out, template, stamp, report, site)
    index += entries
    built += len(entries)

    assets = out / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "search-index.js").write_text(
        "window.SEARCH_INDEX=" + json.dumps(index, ensure_ascii=False, separators=(",", ":")) + ";", encoding="utf-8")
    for name in ("search.js", "progress.js"):
        shutil.copyfile(BUILD_DIR / name, assets / name)
    return built


def module_item(t, lang, site):
    """One entry in an overview page's lesson list: the lesson, where an assumed topic is taught, or 'soon'."""
    link = topic_link(t, lang, site)
    if not link:
        return f'<li class="soon">{html.escape(t["title"])} <em>{UI[lang]["soon"]}</em></li>'
    name = html.escape(link[1])
    if t.get("target"):
        return f'<li class="assumed"><a href="../../{link[0]}" data-id="{t["id"]}">{name}</a> <em>{label(t["taught"])}</em></li>'
    return f'<li><a href="../../{link[0]}" data-id="{t["id"]}">{name}</a></li>'
