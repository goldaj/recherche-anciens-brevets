import csv
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.check_repository import ROOT, check_catalogue, check_links


class CatalogueIntegrity(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / "data", self.root / "data")

    def rewrite(self, table, edit):
        path = self.root / "data" / f"{table}.csv"
        with path.open(newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            fields, rows = reader.fieldnames, list(reader)
        edit(rows)
        with path.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_committed_tables(self):
        self.assertEqual(check_catalogue(self.root), [])

    def test_duplicate_patent(self):
        self.rewrite("candidats", lambda rows: rows.append(rows[0].copy()))
        self.assertTrue(any("doublon" in e for e in check_catalogue(self.root)))

    def test_wrong_publication_url(self):
        self.rewrite("candidats", lambda rows: rows[0].update(source=rows[1]["source"]))
        self.assertTrue(any("URL non concordante" in e for e in check_catalogue(self.root)))

    def test_unknown_component(self):
        self.rewrite("combinaisons", lambda rows: rows[0].update(composants="P17+P999"))
        self.assertTrue(any("composant inconnu" in e for e in check_catalogue(self.root)))

    def test_missing_notice(self):
        self.rewrite("verification_brevets", lambda rows: rows.pop())
        self.assertTrue(any("couverture" in e for e in check_catalogue(self.root)))

    def test_wrong_publication_year(self):
        self.rewrite("verification_brevets", lambda rows: rows[0].update(date_publication="1900-01-01"))
        self.assertTrue(any("date de publication" in e for e in check_catalogue(self.root)))

    def test_unjustified_high_evidence(self):
        for level in ('E3', 'E4', 'E5'):
            with self.subTest(level=level):
                self.rewrite('candidats', lambda rows: rows[0].update(preuve_documentaire=level))
                self.assertTrue(any('E3+ exige' in e for e in check_catalogue(self.root)))

    def test_unknown_evidence_target(self):
        self.rewrite("preuves", lambda rows: rows[0].update(cible="P999"))
        self.assertTrue(any("preuve mal référencée" in e for e in check_catalogue(self.root)))

    def test_missing_qualification(self):
        self.rewrite("qualification", lambda rows: rows.pop())
        self.assertTrue(any("qualification: couverture" in e for e in check_catalogue(self.root)))

    def test_malformed_row(self):
        path = self.root / "data" / "candidats.csv"
        with path.open("a", encoding="utf-8") as fh:
            fh.write("P999,US123A\n")
        self.assertTrue(any("ligne mal formée" in e for e in check_catalogue(self.root)))

    def test_local_links(self):
        (self.root / "readme.md").write_text("[ok](data/candidats.csv) [bad](no.md)", encoding="utf-8")
        self.assertEqual(len(check_links(self.root)), 1)
