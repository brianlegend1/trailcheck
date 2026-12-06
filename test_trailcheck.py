import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from trailcheck import issues


class Links(unittest.TestCase):
    def test_empty_and_incomplete_links(self):
        self.assertEqual(self.check("[empty](<>) [bad](missing guide.md) [unfinished](file "), [])

    def test_title_and_spaces(self):
        found = self.check('[docs](<missing guide.md> "Read this") [more](more.md "More")')
        self.assertEqual([item.split("missing ", 1)[1] for item in found],
                         ["missing guide.md", "more.md"])

    def check(self, body):
        with TemporaryDirectory() as folder:
            doc = Path(folder) / "my file.md"
            doc.write_text(body, encoding="utf-8")
            return list(issues(doc))

    def test_missing_image(self):
        self.assertTrue(self.check("Title\n![pic](gone.png)")[0].endswith(":2: missing gone.png"))

    def test_spaces(self):
        self.assertEqual(self.check("[a](my%20file.md#top) [b](<my file.md>)"), [])

    def test_ignored(self):
        self.assertEqual(self.check("[a](https://example.org) [b](#top) `[c](x)`\n~~~\n[d](x)\n~~~"), [])
