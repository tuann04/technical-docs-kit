import tempfile
import unittest
from pathlib import Path
from validate_docs import validate


class ValidatorTests(unittest.TestCase):
    def check(self, content, route='guides', name='example.md'):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            path = root / 'docs' / route / name
            path.parent.mkdir(parents=True)
            path.write_text(content)
            return validate(path, root, {'guides': ['Goal', 'Procedure']})

    def test_valid(self):
        self.assertEqual(self.check('# Title\n## Goal\nA goal.\n## Procedure\nDo it.'), [])

    def test_missing_heading(self):
        self.assertTrue(self.check('# Title\n## Goal\nA goal.'))

    def test_order(self):
        self.assertTrue(self.check('# Title\n## Procedure\nDo it.\n## Goal\nA goal.'))

    def test_placeholder(self):
        self.assertTrue(self.check('# Title\n## Goal\nTODO: replace\n## Procedure\nDo it.'))

    def test_broken_link(self):
        self.assertTrue(self.check('# Title\n[Missing](missing.md)', name='README.md'))

    def test_fenced_heading_ignored(self):
        self.assertTrue(self.check('# Title\n## Goal\nA goal.\n```md\n## Procedure\nDo it.\n```'))

    def test_unknown_route(self):
        self.assertTrue(self.check('# Title\nContent', route='other'))

    def test_empty_section(self):
        self.assertTrue(self.check('# Title\n## Goal\n## Procedure\nDo it.'))
