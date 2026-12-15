"""Offline behavior checks using synthetic skills."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import tempfile
import unittest


cli = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts" / "xcode-skills"))


class SkillsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "export"
        self.dest = self.root / "agent"
        skill = self.source / "demo"
        skill.mkdir(parents=True)
        self.file = skill / "SKILL.md"
        self.file.write_text("---\nname: demo\ndescription: |\n  a\n  b\n---\nFirst\n")
        self.v1 = cli["inventory"](self.source)

    def install(self, **options):
        with redirect_stdout(StringIO()):
            cli["install"](self.source, self.dest, cli["inventory"](self.source),
                           {"v1": self.v1}, **options)

    def test_metadata_order_is_ignored(self):
        self.file.write_text("---\ndescription: |\n  a\n  b\nname: demo\n---\nFirst\n")
        self.assertEqual(self.v1, cli["inventory"](self.source))

    def test_metadata_and_resource_changes_are_distinct(self):
        self.file.write_text(self.file.read_text().replace("  a", "  c"))
        self.assertEqual(list(cli["compare"](self.v1, cli["inventory"](self.source))),
                         [("metadata", "demo")])
        (self.file.parent / "guide.md").write_text("Example")
        self.assertEqual(list(cli["compare"](self.v1, cli["inventory"](self.source))),
                         [("content", "demo")])

    def test_check_does_not_create_destination(self):
        self.install(check=True)
        self.assertFalse(self.dest.exists())

    def test_update_requires_opt_in(self):
        self.install()
        self.file.write_text(self.file.read_text().replace("First", "Second"))
        self.install()
        self.assertEqual(cli["inventory"](self.dest), self.v1)
        self.install(update=True)
        self.assertEqual(cli["inventory"](self.dest), cli["inventory"](self.source))

    def test_keep_local_edits_and_unrelated_skills(self):
        self.install()
        local = self.dest / "demo" / "SKILL.md"
        local.write_text(local.read_text().replace("First", "Custom"))
        other = self.dest / "other"
        other.mkdir()
        self.install(update=True)
        self.assertIn("Custom", local.read_text())
        self.assertTrue(other.is_dir())

    def test_skip_symlinks(self):
        self.dest.mkdir()
        link = self.dest / "demo"
        link.symlink_to(self.file.parent)
        self.install(update=True)
        self.assertTrue(link.is_symlink())
