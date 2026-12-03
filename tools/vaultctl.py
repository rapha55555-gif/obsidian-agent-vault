#!/usr/bin/env python3
"""Audit conservateur pour un vault Obsidian; aucune dépendance externe.

Usage: python3 tools/vaultctl.py audit [--write-report]
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"(?<!\!)\[\[([^\]]+)\]\]")
KEY_RE = re.compile(r"^([a-z_]+):\s*(.*?)\s*$")
ALLOWED = {
    "decision": {"retenue", "a_confirmer", "remplacee", "abandonnee"},
    "hypothese": {"a_tester", "en_test", "confirmee", "refutee", "suspendue"},
    "idee": {"discutee", "a_explorer", "abandonnee", "integree"},
    "action": {"a_faire", "en_cours", "bloquee", "faite", "annulee"},
}
META_REQUIRED = ("id", "type", "statut", "date", "source", "preuve")


def nfc(text):
    # macOS stores file names decomposed (NFD); links are usually typed composed (NFC)
    return unicodedata.normalize("NFC", text)


def parse_frontmatter(txt):
    if not txt.startswith("---\n"):
        return {}
    marker = txt.find("\n---\n", 4)
    if marker < 0:
        return {}
    result = {}
    for line in txt[4:marker].splitlines():
        m = KEY_RE.match(line)
        if m:
            result[m.group(1)] = m.group(2).strip("\"'")
    return result


def audit(root=ROOT):
    problems = []
    notes = []
    ids = {}
    names = {}
    for p in root.rglob("*.md"):
        if any(part.startswith(".") for part in p.relative_to(root).parts):
            continue
        # README/AGENTS/agent instruction files don't have frontmatter deliberately
        txt = p.read_text(encoding="utf-8")
        meta = parse_frontmatter(txt)
        if meta:
            for field in META_REQUIRED:
                if not meta.get(field):
                    problems.append(("ERROR", p.relative_to(root), f"Metadonnée absente: {field}"))
            if meta.get("id") in ids:
                problems.append(("ERROR", p.relative_to(root), f"ID dupliqué: {meta.get('id')}"))
            ids[meta.get("id")] = p
            typ = meta.get("type")
            stat = meta.get("statut")
            if typ in ALLOWED and stat not in ALLOWED[typ]:
                problems.append(
                    ("ERROR", p.relative_to(root), f"Statut incorrect pour {typ}: {stat}")
                )
            if (
                typ == "hypothese"
                and stat == "confirmee"
                and meta.get("preuve") in ("aucune", "non_evaluee", "")
            ):
                problems.append(("ERROR", p.relative_to(root), "Hypothèse confirmée sans preuve"))
            if (
                typ == "decision"
                and stat == "retenue"
                and meta.get("preuve") in ("aucune", "non_evaluee", "")
            ):
                problems.append(
                    ("ERROR", p.relative_to(root), "Décision retenue sans source explicite")
                )
            if (
                typ == "action"
                and stat == "faite"
                and meta.get("preuve") in ("non_commence", "aucune", "")
            ):
                problems.append(("ERROR", p.relative_to(root), "Action terminée sans trace"))
        notes.append((p, txt))
        names.setdefault(nfc(p.stem), []).append(p)
    for name, ps in names.items():
        if len(ps) > 1:
            problems.append(("WARN", ps[0].relative_to(root), f"Titre en doublon: {name}"))
    canvas_names = {nfc(p.stem) for p in root.rglob("*.canvas")}
    for p, txt in notes:
        for target in LINK_RE.findall(txt):
            norm = nfc(target.split("|", 1)[0].split("#", 1)[0].strip())
            if not norm:
                continue
            if norm.endswith(".canvas"):
                exists = (root / norm).is_file() or any(
                    nfc(x.name) == norm for x in root.rglob("*.canvas")
                )
            else:
                exists = norm in names or norm in canvas_names or (root / (norm + ".md")).exists()
            if not exists:
                problems.append(("WARN", p.relative_to(root), f"Lien introuvable: [[{norm}]]"))
    for p in root.rglob("*.canvas"):
        try:
            canvas = json.loads(p.read_text(encoding="utf-8"))
            nodes = canvas.get("nodes", [])
            identifiers = {n.get("id") for n in nodes}
            for n in nodes:
                if n.get("type") == "file" and not (root / n.get("file", "")).is_file():
                    problems.append(
                        ("ERROR", p.relative_to(root), f"Canvas cible absente: {n.get('file')}")
                    )
            for e in canvas.get("edges", []):
                if e.get("fromNode") not in identifiers or e.get("toNode") not in identifiers:
                    problems.append(
                        ("ERROR", p.relative_to(root), f"Canvas arête cassée: {e.get('id')}")
                    )
        except Exception as exc:
            problems.append(("ERROR", p.relative_to(root), f"Canvas JSON invalide: {exc}"))
    return problems, len(notes), len(list(root.rglob("*.canvas")))


def main():
    ap = argparse.ArgumentParser(description="Audit local de la structure du vault")
    ap.add_argument("command", choices=["audit"])
    ap.add_argument("--write-report", action="store_true")
    args = ap.parse_args()
    issues, notes, canvases = audit()
    lines = [
        f"Audit local du {date.today().isoformat()}",
        f"{notes} fichiers Markdown ; {canvases} Canvas",
        f"{len(issues)} problème(s) potentiel(s) détecté(s).",
        "",
    ]
    if issues:
        for level, path, msg in issues:
            lines.append(f"[{level}] {path} — {msg}")
    else:
        lines.append(
            "Aucun problème structurel détecté. Cela ne prouve PAS la cohérence sémantique des notes."
        )
    print("\n".join(lines))
    if args.write_report:
        report = ROOT / "09 - Revues" / "Rapport audit automatique.md"
        report.write_text(
            "# Rapport automatique — liens et structure\n\n"
            + "\n\n".join(f"- {line}" for line in lines if line)
            + "\n\n> Cet audit ne comprend pas le sens des discussions et ne valide pas les décisions.\n",
            encoding="utf-8",
        )
    sys.exit(1 if any(level == "ERROR" for level, _, _ in issues) else 0)


if __name__ == "__main__":
    main()
