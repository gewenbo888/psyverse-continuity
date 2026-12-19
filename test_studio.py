"""Run with python3 -B -m unittest -v. No accounts, network or fixtures outside this tree."""
from datetime import datetime
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import studio


class Recovery(unittest.TestCase):
    def setUp(self):
        self.rows = studio.validate(studio.read_json("tasks.json"))
        self.tmp = tempfile.TemporaryDirectory(dir=studio.ROOT)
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
        for rule in ["61 23 * * *", "1 24 * * *", "0 9 * * 7", "0;echo 8 * * *",
                     "0\n13 * * *", "0 13 * * *\r\n"]:
            with self.assertRaises(ValueError):
                studio.schedule(rule)

    def test_card_text_is_single_line(self):
        for field in studio.TEXT:
            for separator in ("\n", "\r", "\u2028", "\u2029"):
                with self.subTest(field=field, separator=separator):
                    row = dict(self.rows[-1], **{field: "Demo" + separator + "## Extra"})
                    with self.assertRaises(ValueError):
                        studio.validate(self.rows[:-1] + [row])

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

    def test_invalid_observations_stay_unknown(self):
        sample = studio.read_json("example.json")
        valid = dict(name="trial", receipt="demo", hours=24, actions=0, views=1)
        for field, invalid in [("receipt", ["", " \t", True, None]),
                               ("hours", [True, 24.0, None]),
                               ("actions", [False, True, 0.5, None]),
                               ("views", [True, 1.5, None])]:
            cases = [dict(valid, **{field: value}) for value in invalid]
            cases.append({k: v for k, v in valid.items() if k != field})
            with self.subTest(field=field):
                result = studio.demo(dict(sample, observations=cases + [valid]))
                self.assertEqual([r["rate"] for r in result["observations"]],
                                 [None] * len(cases) + [0])

    def test_clean_export(self):
        files = studio.materials(self.rows)
        studio.export(self.path, files)
        self.assertEqual(len(list(self.path.glob("*.md"))), 30)
        plan = json.loads((self.path / "plan.json").read_bytes())
        self.assertFalse(plan["publish"])
        self.assertEqual([t["enabled"] for t in plan["tasks"]], [False] * 30)
        self.assertEqual(files["index.html"], (studio.ROOT / "index.html").read_bytes())
        with self.assertRaises(FileExistsError):
            studio.export(self.path, files)

    def test_manual_handoff(self):
        for row in self.rows[26:]:
            self.assertIsNone(row["cron"])
            self.assertFalse(studio.due(row, datetime(2030, 1, 1)))
            for field in studio.TEXT:
                self.assertIn(row[field], studio.card(row))
        self.rows[-1]["cron"] = "* * * * *"
        with self.assertRaises(ValueError):
            studio.validate(self.rows)

    def test_legacy_reference(self):
        expected = studio.legacy_hashes()
        files = studio.materials(self.rows)
        for name in expected.keys() - {"manifest.json", "plan.json", "index.html"}:
            self.assertEqual(studio.digest(files[name]), expected[name])
        plan = json.loads(files["plan.json"])
        plan.update(schema="psyverse-continuity/1", tasks=plan["tasks"][:26])
        self.assertEqual(studio.digest(studio.encoded(plan)), expected["plan.json"])
        self.assertEqual(studio.digest((studio.ROOT / "legacy-26.json").read_bytes()),
                         expected["manifest.json"])

    def test_legacy_reference_digest_is_pinned(self):
        changed = studio.read_json("legacy-26.json")
        changed["index.html"] = studio.digest(b"changed")
        with patch.object(Path, "read_bytes", return_value=studio.encoded(changed)):
            with self.assertRaisesRegex(ValueError, "v0.1.0"):
                studio.legacy_hashes()

    def test_v020_reference(self):
        # Only the offline page changed in v0.2.1.
        manifest = json.loads(studio.materials(self.rows)["manifest.json"])
        manifest["index.html"] = "1e7c4d340d5cc5eb1194a9966c31cdbb610fc532cb212c2bbe55cd7b8b81cc6e"
        raw = studio.encoded(manifest)
        self.assertEqual(len(raw), studio.V020_MANIFEST_BYTES)
        self.assertEqual(studio.digest(raw), studio.V020_MANIFEST_SHA256)

    def test_previous_30_card_kit_must_match_in_full(self):
        files = studio.materials(self.rows)
        previous = {**files, "index.html": b"previous offline page"}
        manifest = json.loads(files["manifest.json"])
        manifest["index.html"] = studio.digest(previous["index.html"])
        previous["manifest.json"] = studio.encoded(manifest)
        studio.export(self.path, previous)
        with patch.object(studio, "V020_MANIFEST_SHA256", studio.digest(previous["manifest.json"])):
            self.assertEqual(studio.verify_kit(self.path, files), 30)
            for name in ("index.html", "manifest.json", "30.md", "plan.json"):
                with self.subTest(name=name):
                    path = self.path / name
                    path.write_bytes(files[name] if files[name] != previous[name] else b"changed")
                    with self.assertRaises(ValueError):
                        studio.verify_kit(self.path, files)
                    path.write_bytes(previous[name])
        with self.assertRaises(ValueError):
            studio.verify_kit(self.path, files)

    def test_no_downgrade_or_rewritten_manifest(self):
        files = studio.materials(self.rows)
        studio.export(self.path, files)
        self.assertEqual(studio.verify_kit(self.path, files), 30)
        for n in range(27, 31):
            (self.path / f"{n}.md").unlink()
        with self.assertRaises(ValueError):
            studio.verify_kit(self.path, files)
        for n in range(27, 31):
            name = f"{n}.md"
            (self.path / name).write_bytes(files[name])
        manifest = json.loads(files["manifest.json"])
        (self.path / "30.md").write_bytes(b"changed")
        manifest["30.md"] = studio.digest(b"changed")
        (self.path / "manifest.json").write_bytes(studio.encoded(manifest))
        with self.assertRaises(ValueError):
            studio.verify_kit(self.path, files)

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
