import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from trailcheck import issues


class Links(unittest.TestCase):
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
