"""The fixture course the build tests share: one level, one module, two topics, built in a temporary folder
through build.build_site, the call build.py's main makes, so nothing under _source/ is touched."""
import contextlib, io, tempfile
from pathlib import Path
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

