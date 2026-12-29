import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/research-decision/scripts/audit_units.py"
HEADER = "report_id,study_id,cohort_id,synthesis_id,result_id\n"
ONE = "r,s,c,a,e\n"


class AuditTest(unittest.TestCase):
    def check_file(self, path, status):
        result = subprocess.run([sys.executable, str(SCRIPT), str(path)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, status, result)
        if status == 2:
            self.assertFalse(result.stdout)
            self.assertIn("error", json.loads(result.stderr))
            return
        self.assertFalse(result.stderr)
        return json.loads(result.stdout)

    def check_rows(self, rows, status=0, header=HEADER):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.csv"
            original = (header + rows).encode("utf-8-sig")
            path.write_bytes(original)
            data = self.check_file(path, status)
            self.assertEqual(path.read_bytes(), original)
            return data

    def test_fixture(self):
        data = self.check_file(ROOT / "examples/units.csv", 0)
        self.assertEqual(data["counts"], dict(reports=33, studies=33, cohorts=34,
                                               syntheses=1, results=34))
        self.assertEqual(data["review"], [])

    def test_distinct_syntheses(self):
        data = self.check_rows(ONE + "r,s,c,b,e\nr,s,c,d,e2\n")
        self.assertEqual(data["counts"]["cohorts"], 1)
        self.assertEqual(data["by_synthesis"]["b"]["results"], 1)
        self.assertEqual(data["counts"]["syntheses"], 3)

    def test_duplicate(self):
        data = self.check_rows(ONE + ONE, 1)
        self.assertEqual(data["review"], [{"code": "duplicate_row", "lines": [2, 3]}])
        self.assertEqual(data["counts"]["results"], 1)

    def test_review_types(self):
        for row, code in [
            ("r,s,c,a,e2", "multiple_results_per_cohort"),
            ("r2,s,c,a,e", "result_multiple_reports"),
            ("r,s,c2,b,e", "result_inconsistent_origin"),
            ("r,s2,c,b,e2", "cohort_multiple_studies"),
        ]:
            with self.subTest(row=row):
                data = self.check_rows(ONE + row, 1)
                self.assertEqual([issue["code"] for issue in data["review"]], [code])

    def test_invalid_rows(self):
        for rows in ["", "r,s, ,a,e", "r,s,c,a", "r,s,c,a,e,x", 'r,s,c,a,"e']:
            with self.subTest(rows=rows):
                self.check_rows(rows, 2)

    def test_invalid_headers(self):
        for header in ["", "report_id\n", HEADER.strip() + ",result_id\n"]:
            self.check_rows(ONE, 2, header)

    def test_extra_fields_private(self):
        data = self.check_rows("r,s,c,a,e,private-note", 0, HEADER.strip() + ",notes\n")
        self.assertNotIn("private-note", json.dumps(data))

    def test_bad_encoding_and_missing_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "absent.csv"
            self.check_file(path, 2)
            path.write_bytes(b"\xff\xfe")
            self.check_file(path, 2)


if __name__ == "__main__":
    unittest.main()
