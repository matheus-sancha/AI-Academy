"""Translation build support: pt-BR overviews, the `source:` hash and its --strict check, source_hash.py, and the
home page's links to the slide decks the build wrote.

    python -m unittest          # from _build/

Each test builds a throwaway course (one level, one module, one lesson) in a temporary folder, the way
build.py's main does, so nothing under _source/ is touched.
"""
import contextlib, io, re, subprocess, sys, tempfile, unittest
from pathlib import Path
import build, course, slides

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
"""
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

    def write_deck(self, name, text):
        deck = self.root / "_source" / "slides" / name
        deck.parent.mkdir(parents=True, exist_ok=True)
        deck.write_text(text, encoding="utf-8")

    def build(self):
        """Run the build as build.py's main does; returns the report (--strict fails on any warning or error)."""
        build.OUT, report = self.out, course.Report()
        self.out.mkdir(exist_ok=True)
        meta, sections = build.parse(self.root / "_source" / "basic.md")
        levels, metas = {meta["id"]: sections}, {meta["id"]: meta}
        course.validate(levels, metas, report)
        course.discover(levels, self.root, report)
        with contextlib.redirect_stdout(io.StringIO()):
            build.build_level(meta, sections, levels)
            build.build_index(levels, metas, slides.build(levels, metas, self.root, self.out, report))
        course.build(levels, metas, self.root, self.out, report)
        course.check_internal_links(self.out, report, False)
        return report

    def page(self, rel):
        return (self.out / rel).read_text(encoding="utf-8")


def switch(page):
    """The language switch on a built page: [(href, is current)]."""
    nav = re.search(r'<nav class="lang">(.*?)</nav>', page)
    return [(m[1], bool(m[2])) for m in re.finditer(r'<a href="([^"]+)"( aria-current="page")?>', nav[1])] if nav else []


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
        self.assertEqual(switch(self.c.page("course/mod/index.html")), [])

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
