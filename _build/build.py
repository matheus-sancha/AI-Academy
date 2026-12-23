"""Build the roadmap pages, course pages and PDFs from _source/.

    python build.py            # HTML only
    python build.py --pdf      # HTML + PDFs (needs Microsoft Edge or Chrome)
    python build.py --strict   # release build: fail on any warning (stale markers, broken links, ...)
    python build.py --missing  # also list every topic that has no lesson yet (always counted, never a failure)

Output goes to --out DIR, else $AI_ACADEMY_OUT, else dist/ (gitignored).

Source format — one file per level, _source/<level>.md (see _source/basic.md):
    ---  front matter  ---
        id, order          the level's id (its page is <id>.html) and its place in the course, lowest first
        title, subtitle, tagline, next, next_label
        audience, card     optional: the tag and the description on the home page's card for this level
        continues: yes     optional: the last lesson's Next leads on to the next level's roadmap
        skills_pin: vX.Y.Z optional, in one level only: the copilot-studio-skills release the course is written against
    # <module-id> | <Module title>
    <one-line module intro>
    ## <topic-id> | <Topic title> [| opt, prev, assumed]
    <description, may use **bold** and `code`>
    - doc|video|article|course | <label> | <url>

Module and topic ids are each unique across every level. An `assumed` topic is a pointer: it reuses the id of a
topic taught in a lower level and needs no lesson. Course source format: see course.py.

A roadmap's translation, _source/<level>.pt-BR.md, has the same format: front matter with `source:` and any of
ROADMAP_WORDS, then the same modules and topics, in the same order with the same flags and link targets, in other
words (see translate_roadmap). It is built as <level>.pt-BR.html.

Module ids are slugs, so what the reader sees in a badge, crumb or search row is a *derived* label: the level id's
first letter plus the module's 1-based position in the file (`B3`, `I7`, `A11`). Nothing stores it, reordering
modules renumbers them, and two levels may not start with the same letter. Prose cites `{{module:<id>}}`, never the
badge — the badge is not an identifier.
"""
import datetime, html, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
import course, slides

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv
           else os.environ.get("AI_ACADEMY_OUT") or ROOT / "dist")
TEMPLATE = Path(__file__).resolve().parent / "template.html"
VERIFIED = datetime.date.today().isoformat()


def inline(text):
    t = html.escape(text)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)


def blocks(lines):
    """Render description lines: paragraphs plus '- ' bullet lists (resource lines are filtered out earlier)."""
    out, para, items = [], [], []
    def flush():
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
        if items: out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>"); items.clear()
    for ln in lines:
        if ln.startswith("- "):
            if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
            items.append(ln[2:])
        elif not ln.strip():
            flush()
        else:
            if items: flush()
            para.append(ln.strip())
    flush()
    return "".join(out)


def parse(path):
    """A roadmap file -> (front matter, sections). Also reads a translation, whose front matter holds only words."""
    meta, body = course.front_matter(path.read_text(encoding="utf-8"))
    sections, sec, topic = [], None, None
    for line in body.splitlines():
        if m := re.match(r"# (\S+) \| (.+)$", line):
            sec = {"id": m[1], "title": m[2], "intro": "", "topics": []}
            sections.append(sec); topic = None
        elif m := re.match(r"## (\S+) \| (.+?)(?: \| (.+))?$", line):
            flags = {f.strip() for f in (m[3] or "").split(",") if f.strip()}
            topic = {"id": m[1], "module": sec["id"], "title": m[2], "opt": "opt" in flags, "prev": "prev" in flags,
                     "assumed": "assumed" in flags, "lines": [], "links": []}
            sec["topics"].append(topic)
        elif m := re.match(r"- (doc|video|article|course) \| (.+?) \| (\S+)$", line):
            topic["links"].append({"type": m[1], "label": m[2], "url": m[3]})
        elif topic is not None:
            topic["lines"].append(line)
        elif sec is not None and line.strip():
            sec["intro"] += line.strip()
    letter = meta.get("id", "?")[:1].upper()
    for i, s in enumerate(sections, 1):
        s["num"] = f"{letter}{i}"          # display only: derived from position, never stored in an id
        for t in s["topics"]:
            t["html"] = blocks(t.pop("lines"))
    return meta, sections


def real(topics):
    """The topics a level actually teaches: everything but its assumed-knowledge pointers."""
    return [t for t in topics if not t["assumed"]]


def node(t):
    cls = "node topic" + (" opt" if t["opt"] else "") + (" assumed" if t["assumed"] else "")
    badge = '<span class="badge">Preview</span>' if t["prev"] else ""
    return (f'<a class="{cls}" href="#{t["id"]}" data-id="{t["id"]}">'
            f'<span class="label">{html.escape(t["title"])}</span>{badge}</a>')


def roadmap_html(sections):
    out = []
    for s in sections:
        ts = s["topics"]; half = (len(ts) + 1) // 2
        left, right = ts[:half], ts[half:]
        out.append(
            f'<div class="sec" id="sec-{s["id"]}">'
            f'<div class="col left{" empty" if not left else ""}">{"".join(node(t) for t in left)}</div>'
            f'<a class="node section" href="#{s["id"]}" data-id="{s["id"]}">'
            f'<span class="sec-num">{s["num"]}</span><span class="label">{html.escape(s["title"])}</span></a>'
            f'<div class="col right{" empty" if not right else ""}">{"".join(node(t) for t in right)}</div>'
            f'</div>')
    return "\n".join(out)


def handbook_html(sections, lang, site):
    ui, out = course.UI[lang], []
    for s in sections:
        out.append(f'<section class="hb-sec" id="{s["id"]}"><h2><span class="sec-num">{s["num"]}</span> {html.escape(s["title"])}</h2>'
                   f'<p class="hb-intro">{inline(s["intro"])}</p>')
        for t in s["topics"]:
            if t["assumed"]:
                taught = (f'<p>{ui["taught_in"].format(level=course.label(t["taught"]))}: '
                          f'<a href="{html.escape(site.href(t["target"], lang))}">{html.escape(t["title"])} →</a></p>'
                          if t.get("target") else "")
                out.append(f'<article class="hb-topic assumed" id="{t["id"]}"><h3>{html.escape(t["title"])} '
                           f'<span class="pill assumed">{ui["assumed"]}</span></h3>{t["html"]}{taught}</article>')
                continue
            badges = (f'<span class="pill opt">{ui["opt"]}</span>' if t["opt"] else "") + \
                     ('<span class="pill prev">Preview</span>' if t["prev"] else "")
            links = "".join(
                f'<li><span class="pill {l["type"]}">{ui["types"][l["type"]]}</span> '
                f'<a href="{html.escape(l["url"])}" target="_blank" rel="noopener">{html.escape(l["label"])}</a>'
                f'<span class="url">{html.escape(l["url"])}</span></li>' for l in t["links"])
            out.append(f'<article class="hb-topic" id="{t["id"]}"><h3>{html.escape(t["title"])} {badges}</h3>'
                       f'{t["html"]}<ul class="res">{links}</ul></article>')
        out.append("</section>")
    return "\n".join(out)


def pdf_name(level, lang="en"):
    return f"ai-engineering-on-microsoft-{level}{course.LANGS[lang]}.pdf"


ROADMAP_WORDS = ("title", "subtitle", "tagline", "next_label", "audience", "card")  # what a translation may replace


def shape(sections):
    """What a roadmap translation must keep from its English file: every id, flag and link target, in order."""
    return [item for s in sections for item in [f"module {s['id']}"] + [
        x for t in s["topics"] for x in
        [f"topic {t['id']}" + "".join(f", {f}" for f in ("opt", "prev", "assumed") if t[f])]
        + [f"{t['id']} link {l['type']} {l['url']}" for l in t["links"]]]]


def translate_roadmap(en_path, lang, meta, sections, root, report):
    """The level's roadmap in `lang` from <level>.<lang>.md beside the English file: (meta, sections), or None.

    A translation replaces words only: the front matter's ROADMAP_WORDS, module titles and intros, topic titles,
    descriptions and link labels. Its ids, order, flags and link targets must match the English file, or the build
    fails. Called after course.discover(), so the sections it returns carry the English ones' lessons and targets.
    A lesson or overview with no `title:` of its own takes the translated roadmap's title."""
    path = en_path.with_name(en_path.stem + course.LANGS[lang] + ".md")
    if not path.exists():
        return None
    rel = path.relative_to(root).as_posix()
    tmeta, tsections = parse(path)
    want, have = shape(sections), shape(tsections)
    if want != have:
        n = next((i for i, (a, b) in enumerate(zip(want, have)) if a != b), min(len(want), len(have)))
        report.error(f"{rel}: must keep {en_path.name}'s ids, flags and link targets in order; first difference: "
                     f"{en_path.name} has {want[n] if n < len(want) else 'nothing more'}, "
                     f"the translation has {have[n] if n < len(have) else 'nothing more'}")
        return None
    course.check_sources([{"en": en_path, lang: path}], root, report)
    out = []
    for s, ts in zip(sections, tsections):
        s["titles"].setdefault(lang, ts["title"]); s["intros"].setdefault(lang, ts["intro"])
        topics = []
        for t, tt in zip(s["topics"], ts["topics"]):
            t["titles"].setdefault(lang, tt["title"])
            topics.append({**t, "title": tt["title"], "html": tt["html"], "links": tt["links"]})
        out.append({**s, "title": ts["title"], "intro": ts["intro"], "topics": topics})
    return {**meta, **{k: v for k, v in tmeta.items() if k in ROADMAP_WORDS}}, out


def build_level(meta, sections, levels, out, site, lang="en"):
    """One roadmap page, <level>.html or its translation <level>.<lang>.html."""
    ui, lvl = course.UI[lang], meta["id"]
    order = list(levels)
    above = order[order.index(lvl) + 1] if order.index(lvl) + 1 < len(order) else None
    data = {"level": lvl, "sections": [
        {"id": s["id"], "title": s["title"], "intro": s["intro"],
         "topics": [{**{k: t[k] for k in ("id", "title", "opt", "prev", "assumed", "html", "links")},
                     "lessons": {l: course.lesson_href(t, l) for l in t["sources"]},
                     **({"taught": course.label(t["taught"]), "target": site.href(t["target"], lang)}
                        if t.get("target") else {})}
                    for t in s["topics"]]}
        for s in sections]}
    strings = {k: ui[k] for k in ("section", "opt", "prev_feat", "resources", "read", "soon_lesson", "taught_in",
                                  "reset_confirm", "only_en", "types")}
    strings["read_in"] = {l: course.UI[l]["read_in"] for l in course.LANGS}
    n_topics = sum(len(real(s["topics"])) for s in sections)
    href = f"{lvl}.html"
    page = TEMPLATE.read_text(encoding="utf-8")
    repl = {
        "{{LANG}}": lang, "{{TITLE}}": html.escape(meta["title"]), "{{SUBTITLE}}": html.escape(meta["subtitle"]),
        "{{TAGLINE}}": html.escape(meta["tagline"]), "{{LEVEL_NAV}}": course.level_nav(levels, site, lang),
        "{{HOME_HREF}}": site.href("index.html", lang), "{{HOME}}": ui["home"],
        "{{PDF_HREF}}": f"pdf/{pdf_name(lvl, lang)}", "{{SEARCH_PLACEHOLDER}}": ui["search"],
        "{{SWITCH}}": course.lang_switch(site, href, lang),
        "{{NEXT}}": site.href(meta.get("next") or (f"{above}.html" if above else "index.html"), lang),
        "{{NEXT_LABEL}}": html.escape(meta.get("next_label", "")),
        "{{PROGRESS}}": ui["progress"].format(done='<b id="done-count">0</b>', total=n_topics),
        "{{L_START}}": ui["start"], "{{L_SECTION}}": ui["section"], "{{L_TOPIC}}": ui["topic"], "{{L_OPT}}": ui["opt"],
        "{{L_PREV_FEAT}}": ui["prev_feat"], "{{L_RESET}}": ui["reset"], "{{L_CLOSE}}": ui["close"],
        "{{L_PREV}}": ui["prev"], "{{L_NEXT}}": ui["next"], "{{L_HANDBOOK}}": ui["handbook"],
        "{{STATUS_OPTIONS}}": "".join(f'<option value="{v}">{name}</option>'
                                      for v, name in zip(("", "progress", "done", "skip"), ui["status"])),
        "{{HANDBOOK_STATS}}": ui["handbook_stats"].format(sections=len(sections), topics=n_topics, date=VERIFIED),
        "{{FOOTER}}": ui["roadmap_footer"].format(date=VERIFIED),
        "{{ROADMAP}}": roadmap_html(sections), "{{HANDBOOK}}": handbook_html(sections, lang, site),
        "{{UI}}": json.dumps(strings, ensure_ascii=False).replace("</", "<\\/"),
        "{{DATA}}": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"),
    }
    for k, v in repl.items():
        page = page.replace(k, v)
    target = out / site.href(href, lang)
    target.write_text(page, encoding="utf-8")
    print(f"built {target.name}: {len(sections)} sections, {n_topics} topics")
    return target


def find_browser():
    # Prefer a Playwright headless shell if installed (works where Edge/Chrome headless are blocked by policy).
    shells = sorted(Path.home().glob("AppData/Local/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell.exe"))
    for p in [*map(str, reversed(shells)),
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe"]:
        if Path(p).exists(): return p
    return shutil.which("msedge") or shutil.which("chrome")


def pdf(page, name, out):
    browser = find_browser()
    if not browser: sys.exit("No Edge/Chrome found for PDF export")
    (out / "pdf").mkdir(exist_ok=True)
    target = out / "pdf" / name
    profile = Path(tempfile.gettempdir()) / "ai-academy-pdf-profile"  # isolated from any running browser
    flags = [] if "headless-shell" in browser else ["--headless=new", f"--user-data-dir={profile}"]
    subprocess.run([browser, *flags, "--disable-gpu", "--no-pdf-header-footer", "--window-size=1400,2000",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=8000",
                    f"--print-to-pdf={target}", page.resolve().as_uri() + "?print"],
                   check=True, capture_output=True, timeout=180)
    print(f"built pdf/{name} ({target.stat().st_size // 1024} KB)")


LANG_NAMES = {"en": "English", "pt-BR": "Português (Brasil)"}


def decks_html(decks, words):
    """The home page's slide-deck box: each deck slides.build wrote, linked in each language it has; none, no box."""
    if not decks:
        return ""
    lines = []
    for deck in decks:
        links = " · ".join(f'<a href="slides/{path.name}"' + (f' hreflang="{lang}"' if lang != "en" else "")
                           + f">{LANG_NAMES[lang]}</a>" for lang, path in deck["files"].items())
        before = words["before"].format(level=course.label(deck["level"])) if deck["level"] else ""
        lines.append(f'<li><b>{html.escape(deck["title"])}</b>{before}: {links}</li>')
    return f'<div>{words["decks"]}<ul>{"".join(lines)}</ul></div>'


def build_index(levels, decks, out, site):
    """The home page, index.html, and index.<lang>.html for each language whose UI table has an `index` entry:
    one card per level, in level order, and a link to each slide deck the build wrote."""
    template = (Path(__file__).resolve().parent / "index_template.html").read_text(encoding="utf-8")
    ids = {lvl: [t["id"] for s in sections for t in real(s["topics"])] for lvl, sections in levels.items()}
    for lang in site.langs("index.html"):
        words, cards = course.UI[lang]["index"], []
        for n, (lvl, sections) in enumerate(levels.items(), 1):
            meta, pdf_lang = site.roadmap(lvl, lang), lang if lang in site.langs(f"{lvl}.html") else "en"
            done = f'<b id="{lvl}-done">0</b>'
            tag = words["level"].format(n=n) + (f" · {html.escape(meta['audience'])}" if meta.get("audience") else "")
            cards.append(
                f'<article class="card"><span class="tag">{tag}</span><h2>{html.escape(meta["subtitle"])}</h2>'
                f'<p>{html.escape(meta.get("card") or meta["tagline"])}</p>'
                f'<div class="stats"><span>{words["sections"].format(n=len(sections))}</span>'
                f'<span>{words["topics"].format(n=len(ids[lvl]))}</span>'
                f'<span>{words["done"].format(n=done)}</span></div>'
                f'<div class="bar"><i id="{lvl}-bar"></i></div>'
                f'<div class="actions">'
                f'<a class="btn primary" href="{site.href(f"{lvl}.html", lang)}">{words["open"]}</a>'
                f'<a class="btn" href="pdf/{pdf_name(lvl, pdf_lang)}">PDF</a></div></article>')
        chip = ['<span>{}</span>'] + ['<span style="background:#fff">{}</span>'] * (len(levels) - 1)  # first one filled
        flow = "<b>→</b>".join(c.format(course.label(lvl)) for c, lvl in zip(chip, levels))
        count = words["count"][len(levels) - 1] if len(levels) <= len(words["count"]) else str(len(levels))
        repl = {"{{LANG}}": lang, "{{SWITCH}}": course.lang_switch(site, "index.html", lang),
                "{{KICKER}}": words["kicker"], "{{LEDE}}": words["lede"].format(count=count), "{{LEVEL_FLOW}}": flow,
                "{{LEVEL_CARDS}}": "\n    ".join(cards), "{{LEVEL_IDS}}": json.dumps(ids),
                "{{HOW}}": words["how"], "{{SOURCES}}": words["sources"].format(verified=VERIFIED),
                "{{DECKS}}": decks_html(decks, words), "{{OPENING}}": words["opening"],
                "{{FOOTER}}": words["footer"].format(verified=VERIFIED)}
        page = template
        for k, v in repl.items():
            page = page.replace(k, v)
        (out / site.href("index.html", lang)).write_text(page, encoding="utf-8")
        print(f"built {site.href('index.html', lang)}")


def load_roadmaps(src):
    """The English roadmaps, _source/<level>.md, lowest level first: [(path, meta, sections)]."""
    parsed = []
    for path in sorted(src.glob("*.md")):
        if course.english_of(path) is not None:
            continue  # a translation, read by translate_roadmap()
        meta, sections = parse(path)
        if not meta.get("order", "").isdigit():
            sys.exit(f"error: {path.name}: front matter needs 'order: <n>', the level's place in the course")
        parsed.append((path, meta, sections))
    parsed.sort(key=lambda p: int(p[1]["order"]))
    if len({int(meta["order"]) for _, meta, _ in parsed}) < len(parsed):
        sys.exit("error: two roadmaps share the same 'order'")
    if len({meta["id"][:1].lower() for _, meta, _ in parsed}) < len(parsed):
        sys.exit("error: two roadmaps start with the same letter, so their module badges (B3, I3) would collide")
    return parsed


def build_site(root, out, report, want_pdf=False):
    """Everything build.py writes, from root/_source/ into out/. Problems go to report; the caller decides."""
    out.mkdir(parents=True, exist_ok=True)
    src = root / "_source"
    parsed = load_roadmaps(src)
    levels = {meta["id"]: sections for _, meta, sections in parsed}  # lowest level first
    metas = {meta["id"]: meta for _, meta, _ in parsed}
    course.validate(levels, metas, report)
    course.discover(levels, root, report)
    for path in sorted(src.glob("*.md")):
        if (en := course.english_of(path)) is not None and not en.exists():
            report.error(f"_source/{path.name}: translation without the English roadmap {en.name}")
    roadmaps = {}
    for path, meta, sections in parsed:
        roadmaps[meta["id"]] = {"en": (meta, sections)}
        for lang in list(course.LANGS)[1:]:
            if found := translate_roadmap(path, lang, meta, sections, root, report):
                roadmaps[meta["id"]][lang] = found
    site = course.Site(levels, root, {lvl: {lang: m for lang, (m, _) in by.items()} for lvl, by in roadmaps.items()})
    for lvl, by in roadmaps.items():
        for lang, (meta, sections) in by.items():
            page = build_level(meta, sections, levels, out, site, lang)
            if want_pdf:
                pdf(page, pdf_name(lvl, lang), out)
    decks = slides.build(levels, metas, root, out, report)
    for path in (p for deck in decks for p in deck["files"].values()):
        print(f"built {path.relative_to(out).as_posix()}")
    build_index(levels, decks, out, site)
    print(f"built {course.build(levels, metas, root, out, report, site)} course pages + search index")
    course.check_internal_links(out, report, want_pdf)


if __name__ == "__main__":
    report = course.Report()
    build_site(ROOT, OUT, report, "--pdf" in sys.argv)
    for w in report.warnings:
        print(f"warning: {w}")
    listing = "--missing" in sys.argv
    print(f"info: {len(report.missing)} topics have no lesson yet" + ("" if listing else " (list them with --missing)"))
    if listing:
        for m in report.missing: print(f"  no lesson yet: {m}")
    if report.unknowns:
        print(f"info: {len(report.unknowns)} unknown claims open, oldest since {min(d for d, _ in report.unknowns)}")
        for since, where in sorted(report.unknowns): print(f"  unknown since {since}: {where}")
    for e in report.errors:
        print(f"error: {e}")
    if report.errors or ("--strict" in sys.argv and report.warnings):
        sys.exit(1)
