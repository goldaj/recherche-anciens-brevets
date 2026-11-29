#!/usr/bin/env python3
"""Offline repository checks: structure, links, catalogues and traceable evidence."""
from __future__ import annotations

import csv
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PATTERN = re.compile(r'!?\[[^\]]+\]\(([^)]+)\)')
SCHEMAS = {
    "candidats": {"id", "publication", "annee_publication", "technologie", "source",
                  "preuve_documentaire", "statut_marche_hypothese", "rang_recherche",
                  "cas_usage_a_tester", "reference_contemporaine", "verrous"},
    "combinaisons": {"id", "composants", "architecture", "secteur", "anteriorite", "verrou", "priorite"},
    "verification_brevets": {"id", "publication", "date_publication", "source", "date_consultation",
                             "statut", "localisateur", "limite"},
    "preuves": {"id", "cible", "type", "source", "statut", "date_consultation",
                "localisateur", "affirmation", "limite"},
    "qualification": {"id", "secteur", "decision", "raison_abandon", "delta_a_tester",
                      "comparateur", "kpi", "critere_arret", "prochaine_preuve"},
}
PUB = re.compile(r"[A-Z]{2}[0-9]+[A-Z][0-9]*")
COMPONENTS_NON_PATENT = {"chaleur_batterie"}
DECISIONS = {"a_qualifier", "temoin", "scenario_defavorable", "attente_qualification",
             "prometteur_documentaire", "non_competitif", "archive"}
EVIDENCE_STATES = {"notice_verifiee", "resume_verifie", "texte_verifie", "a_verifier"}


def valid_date(value):
    try:
        d = date.fromisoformat(value)
        return d.isoformat() == value and d <= date.today()
    except (ValueError, TypeError):
        return False


def valid_url(value):
    try:
        u = urlsplit(value)
        return u.scheme == "https" and bool(u.hostname) and not u.username and not u.password
    except ValueError:
        return False


def patent_url(value, publication):
    if not valid_url(value):
        return False
    u = urlsplit(value)
    return (u.hostname == "patents.google.com" and not u.query and not u.fragment
            and u.path in (f"/patent/{publication}", f"/patent/{publication}/en"))


def check_links(root=ROOT):
    errors = []
    for doc in root.rglob("*.md"):
        if any(part in (".git", ".venv", "venv", "node_modules") for part in doc.relative_to(root).parts):
            continue
        for match in PATTERN.finditer(doc.read_text(encoding="utf-8")):
            target = match.group(1).strip()
            if re.match(r"^(https?://|mailto:|data:|#)", target, re.I):
                continue
            relative = unquote(target.split("#")[0].split("?")[0])
            if not relative:
                continue
            linked = (doc.parent / relative).resolve()
            if not linked.is_relative_to(root.resolve()) or not linked.exists():
                errors.append(f"{doc.relative_to(root)} : lien manquant ou hors dépôt : {target}")
    return errors


def read_table(root, table, errors):
    path = root / "data" / f"{table}.csv"
    try:
        with path.open(newline="", encoding="utf-8") as file:
            reader = csv.reader(file, strict=True)
            fields = next(reader, [])
            if len(fields) != len(set(fields)) or set(fields) != SCHEMAS[table]:
                errors.append(f"{table}: colonnes invalides")
                return []
            rows = []
            for number, line in enumerate(reader, 2):
                if len(line) != len(fields) or any(not v.strip() for v in line):
                    errors.append(f"{table}:{number}: ligne mal formée ou champ vide")
                    continue
                rows.append(dict(zip(fields, line)))
    except (OSError, UnicodeError, csv.Error) as exc:
        errors.append(f"{table}: {exc}")
        return []
    if not rows:
        errors.append(f"{table}: aucune entrée")
    return rows


def indexed(rows, field, table, errors):
    result = {}
    for row in rows:
        key = row[field]
        if key in result:
            errors.append(f"{table}: doublon {field}={key}")
        result[key] = row
    return result


def check_catalogue(root=ROOT):
    errors = []
    data = {t: read_table(root, t, errors) for t in SCHEMAS}
    patents = indexed(data["candidats"], "id", "candidats", errors)
    indexed(data["candidats"], "publication", "candidats", errors)
    indexed(data["candidats"], "source", "candidats", errors)
    combos = indexed(data["combinaisons"], "id", "combinaisons", errors)
    notices = indexed(data["verification_brevets"], "id", "verification_brevets", errors)
    qualifications = indexed(data["qualification"], "id", "qualification", errors)
    indexed(data["preuves"], "id", "preuves", errors)
    targets = set(patents) | set(combos)
    if set(notices) != set(patents):
        errors.append("verification_brevets: couverture des candidats incomplète ou références orphelines")
    if set(qualifications) != targets:
        errors.append("qualification: couverture des candidats et assemblages incomplète ou références orphelines")
    for key, row in patents.items():
        pub = row["publication"]
        if not re.fullmatch(r"P\d{2,}", key) or not PUB.fullmatch(pub):
            errors.append(f"{key}: identifiant candidat ou publication invalide")
        if not patent_url(row["source"], pub):
            errors.append(f"{key}: URL non concordante avec la publication")
        year = row["annee_publication"]
        if not year.isascii() or not year.isdigit() or not 1800 <= int(year) <= date.today().year:
            errors.append(f"{key}: année invalide")
        if row["preuve_documentaire"] not in {"E0", "E1", "E2", "E3", "E4", "E5"}:
            errors.append(f"{key}: niveau de preuve invalide")
        elif row["preuve_documentaire"] in {"E3", "E4", "E5"}:
            errors.append(f"{key}: E3+ exige un registre probant de données, protocoles et résultats, non encore implémenté")
        rank = row["rang_recherche"]
        if rank != "non_classe" and not (rank.isascii() and rank.isdigit() and 1 <= int(rank) <= 10):
            errors.append(f"{key}: rang historique invalide")
        if key not in notices:
            continue
        n = notices[key]
        if n["publication"] != pub or n["source"] != row["source"]:
            errors.append(f"{key}: notice non concordante")
        if n["statut"] != "notice_verifiee" or not valid_date(n["date_consultation"]):
            errors.append(f"{key}: consultation non attestée")
        if (not valid_date(n["date_publication"])
                or n["date_publication"][:4] != year
                or n["date_publication"] > n["date_consultation"]):
            errors.append(f"{key}: date de publication non concordante")
    for key, row in combos.items():
        components = row["composants"].split("+")
        if not re.fullmatch(r"C\d{2,}", key) or len(components) < 2 or len(set(components)) != len(components):
            errors.append(f"{key}: identifiant ou liste de composants invalide")
        if any(c not in patents and c not in COMPONENTS_NON_PATENT for c in components):
            errors.append(f"{key}: composant inconnu")
        if sum(c in patents for c in components) < 2:
            errors.append(f"{key}: moins de deux brevets référencés")
    for row in data["preuves"]:
        if (not re.fullmatch(r"R\d{2,}", row["id"]) or row["cible"] not in targets
                or not valid_url(row["source"]) or row["statut"] not in EVIDENCE_STATES):
            errors.append(f"{row['id']}: preuve mal référencée")
        elif row["statut"] == "a_verifier":
            if row["date_consultation"] != "non_verifie":
                errors.append(f"{row['id']}: preuve non vérifiée avec date de validation")
        elif not valid_date(row["date_consultation"]):
            errors.append(f"{row['id']}: date de vérification invalide")
    for key, row in qualifications.items():
        if row["decision"] not in DECISIONS:
            errors.append(f"{key}: décision de qualification inconnue")
    # E2 exige au moins une source indépendante effectivement contrôlée pour le
    # candidat; une source de contexte peut aussi être reliée à un assemblage.
    for key, row in patents.items():
        if row["preuve_documentaire"] != "E2":
            continue
        related = {key} | {c for c,r in combos.items() if key in r["composants"].split("+")}
        if not any(r["cible"] in related and r["type"] in {"article", "revue", "archive"}
                   and r["statut"] in {"resume_verifie", "texte_verifie"} for r in data["preuves"]):
            errors.append(f"{key}: niveau E2 sans référence indépendante contrôlée")
    return errors


if __name__ == "__main__":
    failures = check_links() + check_catalogue()
    if failures:
        print("\n".join(f"ECHEC : {x}" for x in failures))
        sys.exit(1)
    print("OK : liens locaux, candidats, assemblages, notices, preuves et qualification cohérents.")
