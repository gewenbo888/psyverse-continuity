"""Run with python3 -B -m unittest -v. No accounts, network or fixtures outside this tree."""
from datetime import datetime
import json
from pathlib import Path
import tempfile
import unittest

import studio


class Recovery(unittest.TestCase):
    def setUp(self):
        self.rows = studio.validate(studio.read_json("tasks.json"))
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "offline 工作室"

    def test_cycle_and_private_input(self):
        for source in ["21", "26", "04", "14", "00", "01"]:
            rows = studio.read_json("tasks.json")
            rows[20]["inputs"].append(source)
            with self.assertRaises(ValueError):
                studio.validate(rows)

    def test_incomplete_catalog(self):
        with self.assertRaises(ValueError):
            studio.validate(self.rows[:-1])
        self.rows[0]["goal_en"] = ""
        with self.assertRaises(ValueError):
            studio.validate(self.rows)

    def test_broken_schedule(self):
        for rule in ["61 23 * * *", "1 24 * * *", "0 9 * * 7", "0;echo 8 * * *"]:
            with self.assertRaises(ValueError):
                studio.schedule(rule)

    def test_preview(self):
        for minute, ids in [("2026-12-15T09:20", ["22"]), ("2026-12-18T09:20", ["22"]),
                            ("2026-12-20T21:40", ["26"]), ("2026-12-21T09:20", []),
                            ("2026-12-21T08:30", ["03", "17", "20"])]:
            t = datetime.fromisoformat(minute)
            self.assertEqual([r["id"] for r in self.rows if studio.due(r, t)], ids)

    def test_unknown_and_zero(self):
        result = studio.demo(studio.read_json("example.json"))
        self.assertEqual(sorted(map(len, result["groups"].values())), [1, 2])
        self.assertEqual([v["rate"] for v in result["observations"]],
                         [None, None, 0, None, 0.25])
        self.assertFalse(result["release_allowed"])

    def test_clean_export(self):
        files = studio.materials(self.rows)
        studio.export(self.path, files)
        self.assertEqual(len(list(self.path.glob("*.md"))), 26)
        plan = json.loads((self.path / "plan.json").read_bytes())
        self.assertFalse(plan["publish"])
        self.assertEqual([t["enabled"] for t in plan["tasks"]], [False] * 26)
        self.assertEqual(files["index.html"], (studio.ROOT / "index.html").read_bytes())
        with self.assertRaises(FileExistsError):
            studio.export(self.path, files)

    def test_damage_and_unlisted_files(self):
        files = studio.materials(self.rows)
        studio.export(self.path, files)
        card = self.path / "07.md"
        card.write_bytes(b"?" * card.stat().st_size)
        with self.assertRaises(ValueError):
            studio.verify(self.path, files)
        card.unlink()
        with self.assertRaises(ValueError):
            studio.verify(self.path, files)
        card.write_bytes(files[card.name])
        (self.path / "unexpected").touch()
        with self.assertRaises(ValueError):
            studio.verify(self.path, files)

    def test_link_rejected(self):
        files = studio.materials(self.rows)
        studio.export(self.path, files)
        card = self.path / "03.md"
        original = card.rename(self.path.parent / "original")
        try:
            card.symlink_to(original)
        except OSError:
            self.skipTest("symlink creation unavailable")
        with self.assertRaises(ValueError):
            studio.verify(self.path, files)


if __name__ == "__main__":
    unittest.main()
