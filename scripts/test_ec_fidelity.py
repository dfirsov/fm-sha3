"""Regression tests for the declaration map checker, independent of a Lake build."""

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import ec_fidelity as checker


class FidelityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.mapping = root / "Mapping.md"
        self.header = "Lean: `Example.lean`, namespace `Example`.\n"
        (root / "Example.lean").write_text("""
namespace Example
/- Outer /- nested -/
theorem commented : True := by trivial
-/
theorem shared : True := by trivial
namespace First
theorem repeated : True := by trivial
end First
namespace Second
theorem repeated : True := by trivial
theorem onlyHere : True := by trivial
end Second
end Example
""", encoding="utf-8")
        paths = patch.multiple(checker, ROOT=root, MAPPING=self.mapping)
        paths.start()
        self.addCleanup(paths.stop)

    def report(self, rows):
        self.mapping.write_text(self.header + rows, encoding="utf-8")
        with redirect_stdout(io.StringIO()), patch.object(sys, "argv", ["ec_fidelity", "--check"]):
            checker.main()

    def test_shared_and_omitted_rows(self):
        self.report("""| 1 | lemma | a | | `shared` | proof |
| 2 | local hoare | b | | `Example.shared` | proof |
| 3 | phoare | c | | — | omitted |
| 4 | local phoare | d | | `First.repeated` | proof |
Lean: `Example.lean`, namespace `Example.Second`.
| 5 | equiv | e | | `repeated` | proof |
""")
        result, = checker.analyse()
        counts = result["counts"]
        self.assertEqual(counts["ec_lemmas"], 5)
        self.assertEqual(counts["matched"], 4)
        self.assertEqual(counts["distinct"], 3)
        self.assertEqual(counts["omitted"], 1)
        self.assertEqual(counts["aux"], 1)
        self.assertIn("phoare c", result["items"]["omitted"][0])
        self.assertIn("Example.shared", result["items"]["shared"][0])

    def test_ambiguous_suffix_is_not_guessed(self):
        with self.assertRaisesRegex(SystemExit, "First.repeated.*Second.repeated"):
            self.report("| 1 | lemma | a | | `repeated` | proof |")
        self.assertEqual(checker.analyse()[0]["counts"]["ambiguous"], 1)

    def test_wrong_namespace_and_commented_declarations_are_missing(self):
        for name in ("onlyHere", "commented"):
            with self.subTest(name=name), self.assertRaisesRegex(SystemExit, name):
                self.report(f"| 1 | lemma | a | | `{name}` | proof |")

    def test_missing_target_requires_explicit_omission(self):
        with self.assertRaisesRegex(SystemExit, "expected one Lean target"):
            self.report("| 1 | phoare | a | | — | proof |")
