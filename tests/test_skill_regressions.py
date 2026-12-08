import csv
import io
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build


class PublishedSkillsTests(unittest.TestCase):
    def test_all_frontmatter_matches_index(self):
        skills = json.loads((ROOT / "skills.json").read_text())["skills"]
        sources = {path.parent.name: path for path in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual({skill["name"] for skill in skills}, set(sources))
        for skill in skills:
            with self.subTest(skill=skill["name"]):
                source = sources[skill["name"]]
                meta = build.frontmatter(source.read_text(), source.parent.name)
                self.assertEqual(meta["description"], skill["description"])

    def test_invalid_yaml_and_mismatched_folder_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "YAML"):
            build.frontmatter("---\nname: demo\ndescription: heading: invalid\n---\n", "demo")
        with self.assertRaisesRegex(ValueError, "폴더"):
            build.frontmatter("---\nname: demo\ndescription: example\n---\n", "other")

    def test_binary_examples_have_download_links(self):
        sources = [
            ("timetable-checker", "examples/sample_timetable.xlsx"),
            ("timetable-checker", "examples/sample_hours.csv"),
        ]
        for skill, relative in sources:
            with self.subTest(file=relative):
                self.assertTrue((ROOT / "skills" / skill / relative).is_file())
                bundle = (ROOT / "bundles" / f"{skill}.md").read_text()
                self.assertIn(f"{build.RAW}/skills/{skill}/{relative}", bundle)
                with ZipFile(ROOT / "dist" / f"{skill}.zip") as archive:
                    self.assertEqual(
                        archive.read(f"{skill}/{relative}"),
                        (ROOT / "skills" / skill / relative).read_bytes(),
                    )

    def test_expert_aliases_reach_published_search(self):
        site = (ROOT / "site/index.html").read_text()
        data = json.loads(re.search(r"^const DATA = (.+);$", site, re.M)[1])
        expert = next(skill for skill in data["skills"] if skill["id"] == "expert-mode")
        self.assertEqual(set(expert["aliases"]), {"/전문가", "@전문가", "전문가 모드"})
        self.assertIn('data-scene-skill="expert-mode"', site)

    def test_zip_entry_is_reproducible(self):
        def create_zip():
            buffer = io.BytesIO()
            with ZipFile(buffer, "w") as archive:
                build.write_zip_entry(archive, "demo/SKILL.md", "본문")
            return buffer.getvalue()

        first = create_zip()
        self.assertEqual(first, create_zip())
        with ZipFile(io.BytesIO(first)) as archive:
            self.assertEqual(archive.getinfo("demo/SKILL.md").date_time, (1980, 1, 1, 0, 0, 0))
            self.assertEqual(archive.read("demo/SKILL.md").decode(), "본문")


class SkillScriptTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.temp = Path(temporary.name)

    def write_csv(self, columns, *rows):
        path = self.temp / "inputs.csv"
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(columns)
            writer.writerows(rows)
        return path

    def run_script(self, skill, name, *args):
        script = ROOT / "skills" / skill / "scripts" / name
        return subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            capture_output=True, text=True, timeout=30,
        )

    def test_missing_cost_blocks_tax_estimate_in_both_methods(self):
        input_file = self.write_csv(
            ["체결일", "결제일", "종목", "구분", "수량", "단가", "환율"],
            ("2026-01-05", "2026-01-06", "TEST", "매수", 3, 100, 1400),
            ("2026-06-01", "2026-06-02", "TEST", "매도", 10, 1000, 1400),
        )
        report = self.temp / "tax.xlsx"
        for method in ("fifo", "avg"):
            with self.subTest(method=method):
                result = self.run_script("overseas-stock-tax", "fx_tax.py", input_file,
                                         "--year", 2026, "--method", method, "--out", report)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("산출 보류", result.stderr)
                self.assertIn("7주의 취득가", result.stderr)
                self.assertNotIn("납부 예상 세액", result.stdout)
                self.assertFalse(report.exists())

    def test_tax_known_cost_and_ria_are_reported_separately(self):
        input_file = self.write_csv(
            ["체결일", "결제일", "종목", "구분", "수량", "단가", "환율", "계좌"],
            ("2025-06-02", "2025-06-03", "TEST", "매수", 10, 100, 1400, ""),
            ("2026-06-01", "2026-06-02", "TEST", "매도", 10, 1000, 1400, "RIA"),
        )
        expected = "납부 예상 세액: 2,222,000원"
        basic = self.run_script("overseas-stock-tax", "fx_tax.py", input_file, "--year", 2026)
        self.assertEqual(basic.returncode, 0, basic.stderr)
        self.assertIn(expected, basic.stdout)
        self.assertNotIn("RIA 가정 시나리오", basic.stdout)
        report = self.temp / "tax.xlsx"
        scenario = self.run_script("overseas-stock-tax", "fx_tax.py", input_file,
                                   "--year", 2026, "--ria-scenario", "--out", report)
        self.assertEqual(scenario.returncode, 0, scenario.stderr)
        self.assertIn(expected, scenario.stdout)
        self.assertIn("RIA 가정 시나리오: 예상 세액 4,400원", scenario.stdout)
        with report.open("rb") as stream:
            book = load_workbook(stream, read_only=True)
            self.addCleanup(book.close)
            values = {row[0]: row[6] for row in book.active.iter_rows(values_only=True) if row and row[0]}
            self.assertEqual(values["합계"], 2222000)
            self.assertEqual(values["RIA 가정 세액 (요건 미검증)"], 4400)

    def test_field_trip_overlap_counts_unique_dates_and_splits_in_progress_trip(self):
        input_file = self.write_csv(
            ["번호", "이름", "시작일", "종료일"],
            ("1", "김예시", "2026-11-02", "2026-11-06"),
            ("1", "김예시", "2026-11-02", "2026-11-06"),
            ("1", "김예시", "2026-11-04", "2026-11-06"),
            ("1", "김예시", "2026-11-05", "2026-11-05"),
        )
        report = self.temp / "trips.xlsx"
        result = self.run_script("field-trip-manager", "fieldtrip.py", input_file,
                                 "--today", "2026-11-04", "--limit", 5, "--out", report)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("| 1 | 김○○ | 4 | 3 | 2 | 0 |", result.stdout)
        self.assertEqual(result.stdout.count("기간 겹침"), 3)
        self.assertIn("잠정 집계", result.stdout)
        self.assertNotIn("넘음 (예정 포함)", result.stdout)
        book = load_workbook(report, read_only=True)
        self.addCleanup(book.close)
        self.assertEqual(tuple(book["학생별"].values)[1][3:6], (3, 2, 0))
        self.assertIn("잠정 집계", book["집계 기준"]["B3"].value)
        confirmed = self.run_script("field-trip-manager", "fieldtrip.py", input_file, "--rules-confirmed")
        self.assertIn("학교 규정 확인 입력됨", confirmed.stdout)
        self.assertNotIn("잠정 집계", confirmed.stdout)

    def test_expenses_outputs_a_recommended_transfer_plan(self):
        input_file = self.write_csv(
            ["항목", "결제자", "금액", "참여자"],
            ("A", "C13", 7000, "D7"),
            ("B", "C13", 6000, "D6"),
            ("C", "C8", 8000, "D8"),
        )
        result = self.run_script("trip-expense-settlement", "settle.py", input_file, "--round", 1)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("추천 송금 목록 (4건", result.stdout)
        self.assertNotIn("최소 송금", result.stdout)


if __name__ == "__main__":
    unittest.main()
