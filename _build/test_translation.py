"""Translation build support: pt-BR overviews, the `source:` hash and its --strict check, source_hash.py, the
EN / pt-BR switch on every page and pt-BR navigation, translated roadmaps, scenario and home page, and the home
page's links to the slide decks the build wrote.

    python -m unittest          # from _build/

Each test builds a throwaway course (one level, one module, two topics) in a temporary folder through
build.build_site, the call build.py's main makes, so nothing under _source/ is touched.
"""
import contextlib, io, re, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
import build, course

ROADMAP = """---
id: basic
order: 1
title: Fixture
subtitle: Fixture Roadmap
tagline: A one-module course for tests.
---

# mod | The Module
The module's one-line intro.

## alpha | Alpha Topic
What alpha is.

## beta | Beta Topic
What beta is.
"""
ROADMAP_PT = """---
subtitle: Mapa do curso de teste
tagline: Um curso de um módulo para testes.
{source}---

# mod | O Módulo
A introdução do módulo.

## alpha | Tópico Alpha
O que é alpha.

## beta | Tópico Beta
O que é beta.
"""
SCENARIO = "# Reference scenario: In Company\n\n## Systems\n\nThe English scenario.\n"
LESSON = "## TL;DR\n\nAlpha in English.\n"
OVERVIEW = "## What this module is for\n\nThe English overview.\n"


class Course:
    """A fixture course in a temporary folder."""
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root, self.out = Path(self.tmp.name), Path(self.tmp.name) / "dist"
        self.mod = self.root / "_source" / "course" / "mod"
        self.mod.mkdir(parents=True)
        self.write("../../basic.md", ROADMAP)
        self.write("alpha.md", LESSON)
        self.write("overview.md", OVERVIEW)

    def write(self, name, text):
        (self.mod / name).write_text(text, encoding="utf-8")

    def write_source(self, name, text):
        """Write _source/<name>, e.g. basic.pt-BR.md or course/scenario.md."""
        (self.root / "_source" / name).write_text(text, encoding="utf-8")

    def write_deck(self, name, text):
        deck = self.root / "_source" / "slides" / name
        deck.parent.mkdir(parents=True, exist_ok=True)
        deck.write_text(text, encoding="utf-8")

    def build(self):
        """Run the build as build.py's main does; returns the report (--strict fails on any warning or error)."""
        report = course.Report()
        with contextlib.redirect_stdout(io.StringIO()):
            build.build_site(self.root, self.out, report)
        return report

    def page(self, rel):
        return (self.out / rel).read_text(encoding="utf-8")


def switch(page):
    """The language switch on a built page: [(href, is current)] for each language it links."""
    nav = re.search(r'<nav class="lang"[^>]*>(.*?)</nav>', page)
    return [(m[1], bool(m[2])) for m in re.finditer(r'<a href="([^"]+)"( aria-current="page")?>', nav[1])] if nav else []


def switch_note(page):
    """The note beside the switch on a page that has no pt-BR version, or None."""
    nav = re.search(r'<nav class="lang"[^>]*>(.*?)</nav>', page)
    note = re.search(r'<small lang="pt-BR">(.*?)</small>', nav[1]) if nav else None
    return note and note[1]


def links(page, where):
    """The hrefs inside the first element of a built page that matches `where`, a regex capturing its markup."""
    return re.findall(r'href="([^"]+)"', re.search(where, page, re.S)[1])


class Translation(unittest.TestCase):
    def setUp(self):
        self.c = Course()
        self.addCleanup(self.c.tmp.cleanup)

    def translate(self, name, body, source=None):
        """Write <name>.pt-BR.md; source=None records the current hash of <name>.md, "" records none."""
        if source is None:
            source = course.source_hash(self.c.mod / f"{name}.md")
        self.c.write(f"{name}.pt-BR.md", (f"---\nsource: {source}\n---\n" if source else "") + body)

    def strict_failures(self):
        report = self.c.build()
        return report.errors + report.warnings

    def test_english_only_course_builds_clean(self):
        self.assertEqual(self.strict_failures(), [])
        self.assertFalse((self.c.out / "course/mod/index.pt-BR.html").exists())

    def test_every_page_shows_the_switch_with_pt_br_unlinked_where_there_is_no_translation(self):
        self.c.write_source("course/scenario.md", SCENARIO)
        with mock.patch.dict(course.UI["pt-BR"]):  # restored on exit
            del course.UI["pt-BR"]["index"]  # the home page too, as for a language with no home page words
            self.assertEqual(self.strict_failures(), [])  # so no page links a pt-BR file that doesn't exist
        for rel, own in [("index.html", "index.html"), ("basic.html", "basic.html"),
                         ("course/mod/index.html", "../../course/mod/index.html"),
                         ("course/mod/alpha.html", "../../course/mod/alpha.html"),
                         ("course/scenario/index.html", "../../course/scenario/index.html")]:
            with self.subTest(rel):
                page = self.c.page(rel)
                self.assertEqual(switch(page), [(own, True)])
                self.assertIn('<span class="off" lang="pt-BR">pt-BR</span>', page)
                self.assertEqual(switch_note(page), "Disponível só em inglês")

    def test_a_translated_page_has_no_only_in_english_note(self):
        self.translate("alpha", "## TL;DR\n\nAlpha em português.\n")
        self.c.build()
        for rel in ("course/mod/alpha.html", "course/mod/alpha.pt-BR.html"):
            self.assertIsNone(switch_note(self.c.page(rel)), rel)

    def test_pt_br_sidebar_lesson_list_and_prev_next_lead_to_pt_br_where_it_exists(self):
        self.c.write("beta.md", "## TL;DR\n\nBeta in English.\n")
        self.translate("overview", "Visão geral.\n")
        self.translate("alpha", "## TL;DR\n\nAlpha em português.\n")
        self.assertEqual(self.strict_failures(), [])
        pt = self.c.page("course/mod/alpha.pt-BR.html")
        self.assertEqual(links(pt, r'<aside class="side"[^>]*>(.*?)</aside>'),
                         ["../../course/mod/index.pt-BR.html", "../../course/mod/alpha.pt-BR.html",
                          "../../course/mod/beta.html"])
        self.assertEqual(links(pt, r'<nav class="pager">(.*?)</nav>'),
                         ["../../course/mod/index.pt-BR.html", "../../course/mod/beta.html"])
        self.assertEqual(links(self.c.page("course/mod/index.pt-BR.html"), r'<ol class="module-lessons">(.*?)</ol>'),
                         ["../../course/mod/alpha.pt-BR.html", "../../course/mod/beta.html"])
        # an English page still links English, and the English-only lesson leads back to the pt-BR one before it
        self.assertEqual(links(self.c.page("course/mod/alpha.html"), r'<nav class="pager">(.*?)</nav>'),
                         ["../../course/mod/index.html", "../../course/mod/beta.html"])
        self.assertEqual(links(self.c.page("course/mod/beta.html"), r'<nav class="pager">(.*?)</nav>'),
                         ["../../course/mod/alpha.html"])

    def test_pt_br_cross_reference_leads_to_the_pt_br_lesson(self):
        self.translate("alpha", "## TL;DR\n\nAlpha em português.\n")
        self.c.write("overview.md", OVERVIEW + "\nStart with {{topic:alpha}}.\n")
        self.translate("overview", "Comece por {{topic:alpha}}.\n")
        self.assertEqual(self.strict_failures(), [])
        self.assertIn('<a class="xref" href="../../course/mod/alpha.pt-BR.html">',
                      self.c.page("course/mod/index.pt-BR.html"))
        self.assertIn('<a class="xref" href="../../course/mod/alpha.html">', self.c.page("course/mod/index.html"))

    def translate_roadmap(self, body=ROADMAP_PT):
        source = f"source: {course.source_hash(self.c.root / '_source' / 'basic.md')}\n"
        self.c.write_source("basic.pt-BR.md", body.format(source=source))

    def test_translated_roadmap_is_built_and_every_switch_and_pt_br_page_picks_it_up(self):
        self.translate_roadmap()
        self.translate("alpha", "## TL;DR\n\nAlpha em português.\n")
        self.assertEqual(self.strict_failures(), [])
        pt, en = self.c.page("basic.pt-BR.html"), self.c.page("basic.html")
        self.assertIn('<html lang="pt-BR">', pt)
        self.assertIn("Mapa do curso de teste", pt)
        self.assertIn("Tópico Alpha", pt)
        self.assertIn('<div class="start"><span>Comece aqui</span></div>', pt)
        self.assertIn('<div class="start"><span>Start</span></div>', en)
        self.assertNotIn("source:", pt)
        self.assertEqual(switch(en), [("basic.html", True), ("basic.pt-BR.html", False)])
        self.assertEqual(switch(pt), [("basic.html", False), ("basic.pt-BR.html", True)])
        crumbs = links(self.c.page("course/mod/alpha.pt-BR.html"), r'<div class="crumbs">(.*?)</div>')
        self.assertEqual(crumbs[0], "../../basic.pt-BR.html")
        self.assertEqual(links(self.c.page("course/mod/alpha.html"), r'<div class="crumbs">(.*?)</div>')[0],
                         "../../basic.html")
        self.assertIn('"lessons": {"en": "course/mod/alpha.html", "pt-BR": "course/mod/alpha.pt-BR.html"}', pt)

    def test_roadmap_translation_must_keep_the_english_ids(self):
        self.translate_roadmap(ROADMAP_PT.replace("## beta |", "## gamma |"))
        [error] = self.c.build().errors
        self.assertIn("_source/basic.pt-BR.md", error)
        self.assertIn("topic beta", error)
        self.assertFalse((self.c.out / "basic.pt-BR.html").exists())

    def test_roadmap_translation_without_the_english_roadmap_is_an_error(self):
        self.c.write_source("extra.pt-BR.md", ROADMAP_PT.format(source=""))
        self.assertIn("_source/extra.pt-BR.md: translation without the English roadmap extra.md", self.c.build().errors)

    def test_roadmap_translation_without_source_fails_strict(self):
        self.c.write_source("basic.pt-BR.md", ROADMAP_PT.format(source=""))
        [warning] = self.c.build().warnings
        self.assertTrue(warning.startswith("_source/basic.pt-BR.md: no `source:` hash of _source/basic.md"), warning)

    def test_translated_scenario_is_built_with_the_switch_both_ways(self):
        self.c.write_source("course/scenario.md", SCENARIO)
        source = course.source_hash(self.c.root / "_source" / "course" / "scenario.md")
        self.c.write_source("course/scenario.pt-BR.md",
                            f"---\nsource: {source}\n---\n# Cenário de referência: In Company\n\nO cenário.\n")
        self.assertEqual(self.strict_failures(), [])
        pt = self.c.page("course/scenario/index.pt-BR.html")
        self.assertIn("<title>Cenário de referência: In Company", pt)
        self.assertEqual(switch(pt), [("../../course/scenario/index.html", False),
                                      ("../../course/scenario/index.pt-BR.html", True)])
        self.assertEqual(switch(self.c.page("course/scenario/index.html"))[1],
                         ("../../course/scenario/index.pt-BR.html", False))

    def test_home_page_is_built_in_pt_br_once_the_ui_table_has_its_words(self):
        self.translate_roadmap()
        self.assertEqual(self.strict_failures(), [])
        pt = self.c.page("index.pt-BR.html")
        self.assertIn('<html lang="pt-BR">', pt)
        self.assertIn('<span class="tag">Nível 1</span>', pt)
        self.assertIn('<a class="btn primary" href="basic.pt-BR.html">Abrir o mapa do curso</a>', pt)
        self.assertIn("Mapa do curso de teste", pt)
        self.assertEqual(switch(pt), [("index.html", False), ("index.pt-BR.html", True)])
        self.assertEqual(switch(self.c.page("index.html")), [("index.html", True), ("index.pt-BR.html", False)])
        self.assertIn('<nav><a href="index.pt-BR.html">Início</a>', self.c.page("basic.pt-BR.html"))
        self.assertIn('<nav><a href="index.html">Home</a>', self.c.page("basic.html"))

    def test_every_pt_br_label_keeps_the_english_keys_and_placeholders(self):
        def shape(x):  # what a translation must keep: keys, list lengths and {placeholders}, not the words
            if isinstance(x, dict):
                return {k: shape(v) for k, v in x.items()}
            if isinstance(x, list):
                return [shape(v) for v in x]
            return sorted(re.findall(r"\{\w+\}", x))
        self.assertEqual(shape(course.UI["pt-BR"]), shape(course.UI["en"]))

    def test_pt_br_overview_builds_with_a_language_switch_both_ways(self):
        self.translate("overview", "## Para que serve este módulo\n\nA visão geral em português.\n")
        self.assertEqual(self.strict_failures(), [])
        pt, en = self.c.page("course/mod/index.pt-BR.html"), self.c.page("course/mod/index.html")
        self.assertIn('<html lang="pt-BR">', pt)
        self.assertIn("A visão geral em português.", pt)
        self.assertNotIn("The English overview.", pt)
        self.assertIn("Lições", pt)  # pt-BR UI labels
        self.assertIn("The English overview.", en)
        self.assertEqual(switch(en), [("../../course/mod/index.html", True), ("../../course/mod/index.pt-BR.html", False)])
        self.assertEqual(switch(pt), [("../../course/mod/index.html", False), ("../../course/mod/index.pt-BR.html", True)])

    def test_pt_br_overview_front_matter_replaces_the_roadmap_title_and_intro(self):
        self.c.write("overview.pt-BR.md", f"---\ntitle: O Módulo\nintro: A introdução do módulo.\n"
                                          f"source: {course.source_hash(self.c.mod / 'overview.md')}\n---\nCorpo.\n")
        self.assertEqual(self.strict_failures(), [])
        pt = self.c.page("course/mod/index.pt-BR.html")
        self.assertIn("<title>O Módulo", pt)
        self.assertIn("A introdução do módulo.", pt)
        self.assertNotIn("one-line intro", pt)
        self.assertNotIn("source:", pt)

    def test_pt_br_overview_without_the_english_overview_is_an_error(self):
        self.translate("overview", "Corpo.\n", source="00000000")
        (self.c.mod / "overview.md").unlink()
        self.assertIn("mod/overview: translation without the English overview", self.c.build().errors)

    def test_matching_source_hash_builds_clean(self):
        self.translate("alpha", "## TL;DR\n\nAlpha em português.\n")
        self.translate("overview", "Corpo.\n")
        self.assertEqual(self.strict_failures(), [])
        self.assertIn("Alpha em português.", self.c.page("course/mod/alpha.pt-BR.html"))

    def test_changed_english_lesson_fails_strict_naming_both_files(self):
        self.translate("alpha", "## TL;DR\n\nAlpha em português.\n")
        self.c.write("alpha.md", LESSON + "\nA new English paragraph.\n")
        report = self.c.build()
        self.assertEqual(report.errors, [])
        [warning] = report.warnings
        self.assertIn("_source/course/mod/alpha.pt-BR.md", warning)
        self.assertIn("_source/course/mod/alpha.md changed", warning)

    def test_changed_english_overview_fails_strict_naming_both_files(self):
        self.translate("overview", "Corpo.\n")
        self.c.write("overview.md", OVERVIEW + "\nMore.\n")
        [warning] = self.c.build().warnings
        self.assertIn("_source/course/mod/overview.pt-BR.md", warning)
        self.assertIn("_source/course/mod/overview.md changed", warning)

    def test_translation_without_source_fails_strict(self):
        for name in ("alpha", "overview"):
            self.translate(name, "## TL;DR\n\nSem hash.\n", source="")
        warnings = self.c.build().warnings
        self.assertEqual(len(warnings), 2, warnings)
        for name in ("alpha", "overview"):
            self.assertTrue(any(w.startswith(f"_source/course/mod/{name}.pt-BR.md: no `source:`") for w in warnings),
                            warnings)

    def test_hash_is_the_first_8_hex_digits_of_sha256_with_lf_newlines(self):
        self.c.write("alpha.md", "abc\n")
        self.assertEqual(course.source_hash(self.c.mod / "alpha.md"), "edeaaff3")  # sha256("abc\n")
        (self.c.mod / "alpha.md").write_bytes(b"abc\r\n")  # a Windows checkout without .gitattributes
        self.assertEqual(course.source_hash(self.c.mod / "alpha.md"), "edeaaff3")


DECK = """---
title: {title}
level: basic
---
# {title}
A subtitle

Notes:
Title slide notes.

## A slide
<!-- from: alpha -->
- A bullet

Notes:
Lesson: {{{{topic:alpha}}}}.
"""


class SlideDecks(unittest.TestCase):
    def setUp(self):
        self.c = Course()
        self.addCleanup(self.c.tmp.cleanup)

    def deck_links(self):
        return re.findall(r'<a href="(slides/[^"]+)"', self.c.page("index.html"))

    def test_home_page_links_each_deck_the_build_wrote(self):
        self.c.write_deck("demo.md", DECK.format(title="Demo Deck"))
        self.c.write_deck("demo.pt-BR.md", DECK.format(title="Deck de Demonstração"))
        report = self.c.build()
        self.assertEqual(report.errors + report.warnings, [])
        self.assertEqual(self.deck_links(), ["slides/demo.pptx", "slides/demo.pt-BR.pptx"])
        self.assertIn("<b>Demo Deck</b>", self.c.page("index.html"))

    def test_home_page_without_decks_has_no_deck_box(self):
        self.c.build()
        self.assertEqual(self.deck_links(), [])
        self.assertNotIn("Slide decks", self.c.page("index.html"))


class SourceHashCommand(unittest.TestCase):
    """source_hash.py: the one step that makes an updated translation build clean again."""
    def setUp(self):
        self.c = Course()
        self.addCleanup(self.c.tmp.cleanup)

    def run_command(self, *names):
        script = Path(__file__).resolve().parent / "source_hash.py"
        return subprocess.run([sys.executable, str(script), *map(str, names)], capture_output=True, text=True,
                              cwd=self.c.mod, check=True).stdout

    def test_refresh_adds_source_to_a_translation_without_front_matter(self):
        self.c.write("alpha.pt-BR.md", "## TL;DR\n\nAlpha em português.\n")
        self.run_command("alpha.pt-BR.md")
        self.assertEqual(self.c.build().warnings, [])
        text = (self.c.mod / "alpha.pt-BR.md").read_text(encoding="utf-8")
        self.assertEqual(text, f"---\nsource: {course.source_hash(self.c.mod / 'alpha.md')}\n---\n"
                               "## TL;DR\n\nAlpha em português.\n")

    def test_refresh_replaces_a_stale_source_and_keeps_the_rest_of_the_front_matter(self):
        self.c.write("overview.pt-BR.md", "---\ntitle: O Módulo\nsource: 00000000\n---\nCorpo.\n")
        out = self.run_command("overview.pt-BR.md")
        new = course.source_hash(self.c.mod / "overview.md")
        self.assertEqual(out, f"overview.pt-BR.md: source {new} (was 00000000)\n")
        self.assertEqual((self.c.mod / "overview.pt-BR.md").read_text(encoding="utf-8"),
                         f"---\ntitle: O Módulo\nsource: {new}\n---\nCorpo.\n")
        self.assertEqual(self.c.build().warnings, [])

    def test_english_file_prints_its_hash_and_is_left_alone(self):
        before = (self.c.mod / "alpha.md").read_text(encoding="utf-8")
        self.assertEqual(self.run_command("alpha.md"), f"alpha.md: {course.source_hash(self.c.mod / 'alpha.md')}\n")
        self.assertEqual((self.c.mod / "alpha.md").read_text(encoding="utf-8"), before)


if __name__ == "__main__":
    unittest.main()
