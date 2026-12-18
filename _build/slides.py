"""Slide decks: _source/slides/<deck>.md -> <out>/slides/<deck>.pptx (called from build.py).

The .pptx is built, never committed. A deck uses PowerPoint's own standard layouts in a plain 16:9 theme and fills
only their placeholders, with no positions or fonts set on a slide, so a presenter can pick another template under
*Design* and the text reflows into it.

Source format, one file per deck plus an optional translation <deck>.pt-BR.md:
    ---
    title: <the deck's title, for the file's properties>
    level: basic                 the level every `from:` must name a topic or module of
    ---
    # <Title>                    the title slide (Title Slide layout); the lines after it are the subtitle
    ## <Title>                   a slide (Title and Content layout)
    <!-- from: llm, context -->  required on every ## slide: the topics or modules it draws on. Checked against
                                 the roadmaps, so the deck can only claim what a lesson teaches.
    - bullet                     "  - " is a sub-bullet; any other line is a paragraph without a bullet
    ### <Heading>                exactly two of these turn the slide into the Comparison layout, one column each
    Notes:                       required: everything after it, up to the next slide, is the speaker notes
    **bold**, *italic*, `code` (shown plain), and {{topic:<id>}} / {{module:<id>}}, shown as the target's title.

A translation must have the same slides, in the same layouts, drawing on the same topics.
"""
import re

import course

try:
    from pptx import Presentation
    from pptx.enum.lang import MSO_LANGUAGE_ID
    from pptx.oxml.ns import qn
    from pptx.util import Emu
except ImportError:
    raise SystemExit("error: python-pptx is missing, so the slide decks can't be built: pip install -r _build/requirements.txt")

WIDTH = Emu(12192000)  # 13.333 in: PowerPoint's 16:9 default, the same height as the 4:3 template python-pptx ships
LAYOUT = {"title": "Title Slide", "content": "Title and Content", "comparison": "Comparison"}
LANGUAGE = {"en": MSO_LANGUAGE_ID.ENGLISH_UK, "pt-BR": MSO_LANGUAGE_ID.BRAZILIAN_PORTUGUESE}
# The plain theme's text sizes, in points, chosen so the decks fit 16:9 without autofit having to shrink them.
TITLE_PT, BODY_PT = 40, (28, 24, 20)
COMPARISON_PT = {"heading": 28, "body": (22, 20)}
INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`)")
FROM = re.compile(r"<!--\s*from:\s*(.*?)\s*-->")


def parse(path, where, report):
    """A deck's front matter and slides: [{"layout", "title", "body" | "columns", "from", "notes"}]."""
    meta, text = course.front_matter(path.read_text(encoding="utf-8"))
    slides, slide, part = [], None, None
    for n, line in enumerate(text.splitlines(), 1):
        if m := re.match(r"(#{1,3}) (.+)$", line):
            if len(m[1]) == 3:
                if slide is None or slide["layout"] == "title" or part == "notes":
                    report.error(f"{where}:{n}: a ### heading belongs inside a ## slide, before its Notes:")
                    continue
                slide.setdefault("columns", []).append({"heading": m[2].strip(), "body": []})
                slide["layout"], part = "comparison", "columns"
                continue
            slide = {"layout": "title" if m[1] == "#" else "content", "title": m[2].strip(), "body": [],
                     "from": [], "notes": [], "line": n}
            slides.append(slide); part = "body"
        elif slide is None:
            if line.strip():
                report.error(f"{where}:{n}: text before the first slide heading")
        elif f := FROM.fullmatch(line.strip()):
            slide["from"] += [i.strip() for i in f[1].split(",") if i.strip()]
        elif line.strip() == "Notes:":
            part = "notes"
        elif part == "notes":
            slide["notes"].append(line)
        elif part == "columns":
            slide["columns"][-1]["body"].append(line)
        else:
            slide["body"].append(line)
    for s in slides:
        at = f"{where}:{s['line']}"
        s["notes"] = "\n".join(s["notes"]).strip()
        if not s["notes"]:
            report.error(f"{at}: slide '{s['title']}' has no speaker notes (a Notes: section)")
        if s["layout"] != "title" and not s["from"]:
            report.error(f"{at}: slide '{s['title']}' names no lesson it draws on (<!-- from: <topic-id> -->)")
        if s["layout"] == "comparison" and len(s["columns"]) != 2:
            report.error(f"{at}: slide '{s['title']}' has {len(s['columns'])} ### columns; the Comparison layout takes 2")
        if s["layout"] == "comparison" and any(l.strip() for l in s["body"]):
            report.error(f"{at}: slide '{s['title']}' has text before its first ### column, which no placeholder holds")
    if not slides or slides[0]["layout"] != "title":
        report.error(f"{where}: a deck opens with its title slide, a single # heading")
    if sum(s["layout"] == "title" for s in slides) > 1:
        report.error(f"{where}: a deck has one title slide, so one # heading")
    return meta, slides


def check_sources(slides, level, refs, where, report):
    """Every `from:` names a topic or module of the deck's level, so each slide traces to a lesson."""
    for s in slides:
        for ref in s["from"]:
            hit = refs.topics.get(ref) or refs.modules.get(ref)
            if not hit:
                report.error(f"{where}: slide '{s['title']}' draws on '{ref}', which no roadmap has")
            elif hit[0] != level:
                report.error(f"{where}: slide '{s['title']}' draws on '{ref}', which is in {hit[0]}, not {level}")


def check_translation(en, tr, where, report):
    shape = lambda slides: [(s["layout"], sorted(s["from"])) for s in slides]
    if shape(en) != shape(tr):
        report.error(f"{where}: its slides differ from the English deck's in number, layout or `from:` topics")


def expand(text, refs, where, report):
    """{{topic:}} and {{module:}} become the target's title: a slide can't link, but it can't go stale either."""
    def sub(m):
        if m[1] in ("topic", "module") and m[2] and (hit := refs.target(m[1], m[2])):
            return hit[0]
        report.error(f"{where}: {m[0]} names no {m[1] or 'target'} in any roadmap")
        return m[0]
    return refs.MACRO.sub(sub, text)


def runs(paragraph, text, lang):
    for piece in filter(None, INLINE.split(text)):
        bold, italic = piece.startswith("**"), piece.startswith("*") and not piece.startswith("**")
        r = paragraph.add_run()
        r.text = piece[2:-2] if bold else piece[1:-1] if italic or piece.startswith("`") else piece
        r.font.language_id = LANGUAGE[lang]
        if bold: r.font.bold = True
        if italic: r.font.italic = True


def fill(frame, lines, lang):
    """Body lines into a placeholder: "- " a bullet, "  - " a sub-bullet, anything else a paragraph with no bullet."""
    lines = [l for l in lines if l.strip()]
    for i, line in enumerate(lines):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        if m := re.match(r"( *)- (.*)", line):
            p.level = 1 if len(m[1]) >= 2 else 0
            runs(p, m[2], lang)
        else:
            p._p.get_or_add_pPr().insert(0, p._p.makeelement(qn("a:buNone"), {}))
            p._p.get_or_add_pPr().set("marL", "0"); p._p.get_or_add_pPr().set("indent", "0")
            runs(p, line.strip(), lang)


def notes(frame, text, lang):
    for i, para in enumerate(re.split(r"\n\s*\n", text)):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        runs(p, " ".join(l.strip() for l in para.splitlines()), lang)


def sizes(element, points):
    """Set lvl1pPr.. sizes in a txStyles body style or a placeholder's list style."""
    for lvl, pt in enumerate(points, 1):
        ppr = element.find(qn(f"a:lvl{lvl}pPr"))
        if ppr is None:
            ppr = element.makeelement(qn(f"a:lvl{lvl}pPr"), {}); element.append(ppr)
        rpr = ppr.find(qn("a:defRPr"))
        if rpr is None:
            rpr = ppr.makeelement(qn("a:defRPr"), {}); ppr.append(rpr)
        rpr.set("sz", str(pt * 100))


def plain_theme():
    """python-pptx's default Office theme and layouts, widened to 16:9, with text sized for these decks."""
    prs = Presentation()
    factor = WIDTH / prs.slide_width
    # Layouts first: one that inherits a position from the master reads the master's, which must not be widened yet.
    # All four values are written, because setting one on an inheriting placeholder zeroes the others.
    for part in (*prs.slide_layouts, prs.slide_master):
        boxes = [(shp, shp.left, shp.top, shp.width, shp.height) for shp in part.shapes if shp.left is not None]
        for shp, left, top, width, height in boxes:
            shp.left, shp.top = Emu(round(left * factor)), top
            shp.width, shp.height = Emu(round(width * factor)), height
    prs.slide_width = WIDTH
    prs.element.find(qn("p:sldSz")).attrib.pop("type", None)  # it still said screen4x3
    styles = prs.slide_master.element.find(qn("p:txStyles"))
    sizes(styles.find(qn("p:titleStyle")), (TITLE_PT,))
    sizes(styles.find(qn("p:bodyStyle")), BODY_PT)
    comparison = next(l for l in prs.slide_layouts if l.name == LAYOUT["comparison"])
    for ph in comparison.placeholders:
        if ph.placeholder_format.idx in (1, 2, 3, 4):
            body = ph.text_frame._txBody
            lst = body.find(qn("a:lstStyle"))
            if lst is None:
                lst = body.makeelement(qn("a:lstStyle"), {}); body.insert(1, lst)
            heading = ph.placeholder_format.idx in (1, 3)
            sizes(lst, (COMPARISON_PT["heading"],) if heading else COMPARISON_PT["body"])
    return prs


def title(meta, slides):
    """A deck's title: its front matter's, else its title slide's."""
    return meta.get("title", slides[0]["title"] if slides else "")


def render(meta, slides, lang, refs, where, report):
    prs = plain_theme()
    layouts = {l.name: l for l in prs.slide_layouts}
    expand_here = lambda text: expand(text, refs, where, report)
    for s in slides:
        slide = prs.slides.add_slide(layouts[LAYOUT[s["layout"]]])
        ph = {p.placeholder_format.idx: p for p in slide.placeholders}
        slide.shapes.title.text_frame.text = ""
        runs(slide.shapes.title.text_frame.paragraphs[0], expand_here(s["title"]), lang)
        if s["layout"] == "comparison":
            for (head, body), col in zip(((1, 2), (3, 4)), s["columns"]):
                runs(ph[head].text_frame.paragraphs[0], expand_here(col["heading"]), lang)
                fill(ph[body].text_frame, [expand_here(l) for l in col["body"]], lang)
        else:
            fill(ph[1].text_frame, [expand_here(l) for l in s["body"]], lang)
        notes(slide.notes_slide.notes_text_frame, expand_here(s["notes"]), lang)
    props = prs.core_properties
    props.title, props.language = title(meta, slides), lang
    props.author = props.last_modified_by = "AI Academy build"
    return prs


def build(levels, metas, root, out, report):
    """Build every deck in _source/slides/, and its translation.

    Returns the decks written, in file order: [{"title", "level": the English deck's, "files": {lang: path}}].
    """
    src = root / "_source" / "slides"
    refs = course.Refs(levels, metas)
    written = []
    for path in sorted(p for p in src.glob("*.md") if not p.name.endswith(".pt-BR.md")):
        decks = {lang: src / f"{path.stem}{suffix}.md" for lang, suffix in course.LANGS.items()}
        parsed = {}
        for lang, p in decks.items():
            if not p.exists(): continue
            where = p.relative_to(root).as_posix()
            meta, slides = parse(p, where, report)
            if meta.get("level") not in levels:
                report.error(f"{where}: front matter needs 'level: <id>' naming a roadmap ({', '.join(levels)})")
            else:
                check_sources(slides, meta["level"], refs, where, report)
            if lang != "en" and "en" in parsed:
                check_translation(parsed["en"][1], slides, where, report)
            parsed[lang] = (meta, slides, where)
        files = {}
        for lang, (meta, slides, where) in parsed.items():
            target = out / "slides" / f"{path.stem}{course.LANGS[lang]}.pptx"
            target.parent.mkdir(parents=True, exist_ok=True)
            render(meta, slides, lang, refs, where, report).save(target)
            files[lang] = target
        meta, slides, _ = parsed["en"]
        written.append({"title": title(meta, slides), "level": meta.get("level", ""), "files": files})
    for p in sorted(src.glob("*.pt-BR.md")):
        if not (src / p.name.replace(".pt-BR.md", ".md")).exists():
            report.error(f"{p.relative_to(root).as_posix()}: translation without the English deck")
    return written
