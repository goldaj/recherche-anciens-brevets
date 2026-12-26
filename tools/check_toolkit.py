from tempfile import TemporaryDirectory
from types import ModuleType

from check_results import ABS_TOL, REL_TOL, JOBS, compare_csv
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

PIN = "e5041c177f31f4f46d03eabd664e2c9ba9bf826f"
ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = os.environ.get("AGENT_TOOLKIT_DIR")


def blob(path):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", TOOLKIT, "cat-file", "blob", PIN + ":" + path],
        env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
    )


def entry(capability, path):
    catalog = json.loads(blob("catalog/capabilities.json"))
    if not any(item["id"] == capability and item["status"] == "available"
               and path in item["entrypoints"] for item in catalog["capabilities"]):
        raise ValueError(f"Missing pinned entry: {capability}")
    return blob(path)


def module(capability, path):
    shared = ModuleType(Path(path).stem)
    exec(compile(entry(capability, path), path, "exec"), shared.__dict__)
    return shared


class CsvParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shared = module("scientific-csv-comparison",
                            "tools/scientific-research/reproducibility/compare_csv.py")

    def test_existing_tables(self):
        self.assertEqual((ABS_TOL, REL_TOL), (self.shared.ABS_TOL, self.shared.REL_TOL))
        with TemporaryDirectory() as folder:
            for generator, name, fields in JOBS:
                reference = ROOT / "resultats" / name
                actual = Path(folder) / name
                with self.subTest(table=name):
                    subprocess.run([sys.executable, "-B", "-m", generator, "--out", str(actual)],
                                   cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
                    self.assertIsNone(compare_csv(reference, actual, fields))
                    self.assertIsNone(self.shared.compare_csv(reference, actual, fields))

    def test_synthetic_verdicts(self):
        with TemporaryDirectory() as folder:
            left, right = Path(folder) / "left.csv", Path(folder) / "right.csv"
            left.write_text("label,value\na,0\nb,1000000000\n", encoding="utf-8")
            for rows, ok in (
                ("a,0\nb,1e9", True),
                ("a,1e-9\nb,1e9", True),
                ("a,1.1e-9\nb,1e9", False),
                ("a,0\nb,1000000000.09", True),
                ("a,0\nb,1000000000.11", False),
                ("a,nan\nb,1e9", False),
                ("a,0\nb,inf", False),
                ("x,0\nb,1e9", False),
                ("a,0", False),
                ("a,0\nb", False),
            ):
                right.write_text("label,value\n" + rows + "\n", encoding="utf-8")
                with self.subTest(rows=rows):
                    for check in (compare_csv, self.shared.compare_csv):
                        if ok:
                            self.assertIsNone(check(left, right, {"value"}))
                        else:
                            with self.assertRaises(ValueError):
                                check(left, right, {"value"})


if __name__ == "__main__":
    if not TOOLKIT:
        sys.exit("Set AGENT_TOOLKIT_DIR to a trusted local clone")
    unittest.main(verbosity=2)
