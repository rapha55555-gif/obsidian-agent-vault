#!/usr/bin/env python3
"""Tests for vaultctl: the template vault must be clean, and each rule must fire on a bad vault."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vaultctl  # noqa: E402


def note(meta, body=""):
    head = "\n".join(f"{k}: {v}" for k, v in meta.items())
    return f"---\n{head}\n---\n\n{body}\n"


class AuditTests(unittest.TestCase):
    def test_frontmatter(self):
        m = vaultctl.parse_frontmatter("---\nid: DEC-001\ntype: decision\nstatut: retenue\n---\n")
        self.assertEqual(m["id"], "DEC-001")
        self.assertEqual(vaultctl.parse_frontmatter("no frontmatter"), {})

    def test_template_vault_is_clean(self):
        issues, notes, canvases = vaultctl.audit()
        self.assertGreater(notes, 10)
        self.assertGreaterEqual(canvases, 1)
        self.assertEqual(issues, [])

    def test_rules_fire_on_bad_vault(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = dict(date="2026-01-01", source="SRC-1")
            (root / "H.md").write_text(
                note(
                    dict(id="HYP-1", type="hypothese", statut="confirmee", preuve="aucune", **base)
                )
            )
            (root / "D.md").write_text(
                note(dict(id="HYP-1", type="decision", statut="peut-etre", preuve="x", **base))
            )
            (root / "A.md").write_text(
                note(
                    dict(id="ACT-1", type="action", statut="faite", preuve="aucune", **base),
                    "[[Missing note]]",
                )
            )
            (root / "M.md").write_text(note(dict(id="X-1", type="idee", statut="discutee", **base)))
            (root / "c.canvas").write_text(
                json.dumps(
                    {
                        "nodes": [{"id": "a", "type": "file", "file": "nope.md"}],
                        "edges": [{"id": "e", "fromNode": "a", "toNode": "zz"}],
                    }
                )
            )
            issues, _, _ = vaultctl.audit(root)
            messages = " | ".join(m for _, _, m in issues)
            for expected in (
                "Hypothèse confirmée sans preuve",
                "ID dupliqué",
                "Statut incorrect pour decision",
                "Action terminée sans trace",
                "Lien introuvable",
                "Metadonnée absente: preuve",
                "Canvas cible absente",
                "Canvas arête cassée",
            ):
                self.assertIn(expected, messages)


if __name__ == "__main__":
    unittest.main()
