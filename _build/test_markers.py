"""Maintenance markers: an `unknown` block is hidden from readers but still counted and aged by the build
(#153, Matheus's decision of 2026-12-23).

    python -m unittest          # from _build/
"""
import unittest
from test_translation import Course, LESSON


def unknown_block(since):
    return f"\n<!-- unknown since={since} -->\nThe beta setting is on by default.\n<!-- /unknown -->\n"


class UnknownBlocks(unittest.TestCase):
    def setUp(self):
        self.c = Course()
        self.addCleanup(self.c.tmp.cleanup)

    def test_built_page_shows_an_unknown_block_as_ordinary_text_with_no_callout(self):
        self.c.write("alpha.md", LESSON + unknown_block("2026-12"))
        report = self.c.build()
        page = self.c.page("course/mod/alpha.html")
        self.assertIn("<p>The beta setting is on by default.</p>", page)
        self.assertNotIn("Not yet verified", page)
        self.assertNotIn("callout unknown", page)
        self.assertNotIn("<blockquote", page)
        self.assertEqual(report.errors + report.warnings, [])
        self.assertEqual(report.unknowns, [("2026-12", "_source/course/mod/alpha.md:5")])

    def test_stale_unknown_block_still_warns_as_stale(self):
        self.c.write("alpha.md", LESSON + unknown_block("2020-01"))
        report = self.c.build()
        self.assertEqual(report.errors, [])
        self.assertEqual(len(report.warnings), 1)
        self.assertIn("alpha.md:5: unknown block since 2020-01 is older than", report.warnings[0])
        self.assertNotIn("Not yet verified", self.c.page("course/mod/alpha.html"))


if __name__ == "__main__":
    unittest.main()
