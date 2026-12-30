import csv
import io
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote
from zipfile import ZipFile

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build
from merge_map import MERGED


class PublishedSkillsTests(unittest.TestCase):
    def test_every_skill_entry_and_download_carries_its_official_credit(self):
        entries = {path.parent.name: path for path in (ROOT / "skills").glob("*/SKILL.md")}
        entries.update({
            old: ROOT / "skills" / current / "references" / old / "guide.md"
            for old, current in MERGED.items()
        })
        for name, entry in entries.items():
            with self.subTest(skill=name):
                url = f"https://skill.songpro.app/?skill={name}#skills"
                credit = f"송프로판 제작·편집: 송동석 (Songpro) · [공식 출처]({url})"
                source = entry.read_text(encoding="utf-8")
                heading = re.search(r"^# .+$", source, re.M)
                self.assertIsNotNone(heading)
                self.assertTrue(source[heading.end():].startswith(f"\n\n{credit}\n"))
                self.assertIn(credit, (ROOT / "bundles" / f"{name}.md").read_text())
                with ZipFile(ROOT / "dist" / f"{name}.zip") as archive:
                    self.assertIn(credit, archive.read(f"{name}/SKILL.md").decode())

    def test_mixed_license_notices_limit_permissions_to_creator_material(self):
        examples = {
            "dev-build": ("MIT-superpowers.txt", "MIT-mattpocock-skills.txt", "MIT-andrej-karpathy-skills.txt"),
            "sp-test-driven-development": ("MIT-superpowers.txt",),
            "songpro-landing": ("MIT-im-not-ai.txt", "Apache-2.0-anthropic-skills.txt"),
            "impeccable": ("Apache-2.0-impeccable.txt",),
        }
        for name, licenses in examples.items():
            with self.subTest(skill=name):
                with ZipFile(ROOT / "dist" / f"{name}.zip") as archive:
                    notice = archive.read(f"{name}/LICENSE.md").decode()
                self.assertIn("제작자가 권리를 보유한 부분", notice)
                self.assertIn("사전 허락이 필요합니다", notice)
                self.assertIn("mailto:diungst.me@gmail.com", notice)
                self.assertNotIn("CC BY-NC 4.0", notice)
                self.assertIn(notice.strip(), (ROOT / "bundles" / f"{name}.md").read_text())
                for filename in licenses:
                    license_text = (ROOT / "licenses" / filename).read_text().strip()
                    self.assertIn(license_text, notice)

    def test_current_downloads_and_site_list_creator_permission_terms(self):
        for page in ("index", "license", "guide", "notices"):
            with self.subTest(page=page):
                content = (ROOT / f"site/{page}.html").read_text()
                self.assertIn('href="mailto:diungst.me@gmail.com"', content)
                self.assertNotIn("비영리 사용·수정·공유 가능", content)
        terms = (ROOT / "site/license.html").read_text()
        self.assertIn("CC BY-NC 4.0", terms)
        self.assertIn("당시 라이선스 조건에 따라 계속 이용할 수 있습니다", terms)
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        for plugin in marketplace["plugins"]:
            self.assertNotEqual(plugin.get("license"), "CC-BY-NC-4.0")
        with ZipFile(ROOT / "dist/packs/songpro-all.zip") as archive:
            router = archive.read("songpro-all/SKILL.md").decode()
        self.assertIn(build.PERMISSION_NOTICE, router)

    def test_catalog_examples_and_related_skills_match_each_active_skill(self):
        index = json.loads((ROOT / "skills.json").read_text())
        website = (ROOT / "site/index.html").read_text()
        data = json.loads(re.search(r"^const DATA = (.+);$", website, re.M)[1])
        active = {skill["name"]: skill for skill in index["skills"]}
        self.assertEqual({card["id"] for card in data["skills"]}, set(active))
        for card in data["skills"]:
            name = card["id"]
            with self.subTest(skill=name):
                self.assertEqual(card["example"], active[name]["example"])
                self.assertEqual(card["related"], active[name]["related"])
                self.assertTrue(card["example"].strip())
                self.assertTrue(card["related"])
                for item in card["related"]:
                    self.assertIn(item["id"], active)
                    self.assertNotEqual(item["id"], name)
                    self.assertTrue(item["reason"].strip())
                bundle = (ROOT / "bundles" / f"{name}.md").read_text()
                self.assertIn(card["example"], bundle)

    def test_link_pack_lists_active_skill_entries_without_embedded_guides(self):
        index = json.loads((ROOT / "skills.json").read_text())
        link_pack = ROOT / "bundles/packs/songpro-all-links.md"
        content = link_pack.read_text()
        for skill in index["skills"]:
            self.assertIn(f"]({skill['skill_md']})", content)
        self.assertEqual(content.count("/SKILL.md)"), index["count"])
        self.assertNotIn("<!-- 참고 파일:", content)
        self.assertLess(link_pack.stat().st_size, (ROOT / "bundles/packs/songpro-all.md").stat().st_size // 30)
        self.assertEqual(link_pack.read_bytes(), (ROOT / "site/dl" / link_pack.name).read_bytes())

    def test_old_urls_preserve_stage_without_adding_active_skill(self):
        index = json.loads((ROOT / "skills.json").read_text())
        website = (ROOT / "site/index.html").read_text()
        data = json.loads(re.search(r"^const DATA = (.+);$", website, re.M)[1])
        self.assertEqual(data["legacy"], MERGED)
        self.assertFalse(set(MERGED) & {skill["name"] for skill in index["skills"]})
        self.assertEqual(index["count"], len(data["skills"]))
        for old, current in MERGED.items():
            with self.subTest(skill=old):
                stage = ROOT / "skills" / current / "references" / old
                self.assertTrue((ROOT / "bundles" / f"{old}.md").is_file())
                self.assertEqual(index["legacy"][old]["skill"], current)
                self.assertIn(f"/skills/{current}/references/{old}/guide.md", index["legacy"][old]["skill_md"])
                with ZipFile(ROOT / "dist" / f"{old}.zip") as archive:
                    self.assertEqual(archive.read(f"{old}/SKILL.md"), (stage / "guide.md").read_bytes())

    def test_supporting_files_are_published_in_each_skill(self):
        declared_path = re.compile(r"(?:`|\]\()((?:references|examples|scripts)/[^\s`<>)]*)(?:`|\))")
        for source in sorted((ROOT / "skills").glob("*/SKILL.md")):
            folder = source.parent
            name = folder.name
            with self.subTest(skill=name):
                bundle = (ROOT / "bundles" / f"{name}.md").read_text()
                for relative in declared_path.findall(source.read_text()):
                    self.assertTrue((folder / relative).exists(), relative)
                with ZipFile(ROOT / "dist" / f"{name}.zip") as archive:
                    for subdir in ("references", "examples", "scripts"):
                        for file in (folder / subdir).rglob("*"):
                            if not file.is_file() or "__pycache__" in file.parts:
                                continue
                            relative = file.relative_to(folder).as_posix()
                            self.assertEqual(archive.read(f"{name}/{relative}"), file.read_bytes())
                            if file.name.startswith("LICENSE") or "licenses" in file.relative_to(folder).parts:
                                continue
                            self.assertTrue(
                                f"참고 파일: `{relative}`" in bundle
                                or f"{build.RAW}/skills/{name}/{quote(relative)}" in bundle,
                                relative,
                            )

    def test_reference_links_survive_markdown_bundle_and_pack(self):
        skill = "ui-ux-design"
        handbook = (ROOT / "skills" / skill / "references/themes.md").read_bytes()
        for file in (ROOT / "bundles" / f"{skill}.md", ROOT / "bundles/packs/songpro-dev.md"):
            with self.subTest(file=file):
                self.assertIn(f"]({build.RAW}/skills/{skill}/references/themes.md)", file.read_text())
        with ZipFile(ROOT / "dist/packs/songpro-dev.zip") as archive:
            self.assertEqual(archive.read(f"songpro-dev/skills/{skill}/references/themes.md"), handbook)
        self.assertIn(
            f"{build.RAW}/skills/songpro-landing/references/theme-showcase.pdf",
            (ROOT / "bundles/songpro-landing.md").read_text(),
        )

    def test_each_design_theme_cites_an_external_source(self):
        table = (ROOT / "skills/ui-ux-design/references/themes.md").read_text().split("## 조합 예시", 1)[0]
        rows = re.findall(r"^\| .+ \([^)]+\) \|.*$", table, flags=re.M)
        self.assertGreaterEqual(len(rows), 24)
        for row in rows:
            self.assertIn("](https://", row.split("|")[-2])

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

    def test_new_skills_section_replaces_fixed_scenes(self):
        site = (ROOT / "site/index.html").read_text()
        self.assertNotIn("바로 꺼내 쓰는 네 가지", site)
        self.assertIn('<div class="scenes" id="new-scenes"></div>', site)
        self.assertIn("renderNewScenes()", site)
        data = json.loads(re.search(r"^const DATA = (.+);$", site, re.M)[1])
        self.assertTrue(any(skill.get("added") for skill in data["skills"]))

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

    def test_impeccable_cross_platform_bundle_and_zip(self):
        bundle = (ROOT / "bundles/impeccable.md").read_text(encoding="utf-8")
        for ref in ("references/platforms.md", "references/craft-floor-ko.md", "references/commands-ko.md"):
            self.assertIn(f"참고 파일: `{ref}`", bundle)
        for upstream in ("references/upstream/SKILL.md", "references/upstream/scripts/impeccable"):
            self.assertIn(f"{build.RAW}/skills/impeccable/{upstream}", bundle)
        self.assertIn("Paul Bakaus", bundle)
        self.assertIn("Apache License", bundle)

        with ZipFile(ROOT / "dist/impeccable.zip") as archive:
            names = set(archive.namelist())
            for expected in (
                "impeccable/SKILL.md",
                "impeccable/agents/openai.yaml",
                "impeccable/references/platforms.md",
                "impeccable/references/craft-floor-ko.md",
                "impeccable/references/commands-ko.md",
                "impeccable/references/upstream/LICENSE",
                "impeccable/references/upstream/NOTICE.md",
                "impeccable/references/upstream/scripts/impeccable",
            ):
                self.assertIn(expected, names)
            launcher_info = archive.getinfo("impeccable/references/upstream/scripts/impeccable")
            self.assertEqual(launcher_info.external_attr >> 16, 0o100755)


class SkillScriptTests(unittest.TestCase):
    def test_task_brief_accepts_english_and_korean_plan_headings(self):
        script = ROOT / "skills/dev-build/references/sp-subagent-driven-development/scripts/task-brief"
        plan = self.temp / "plan.md"
        output = self.temp / "brief.md"
        for heading in ("Task", "작업"):
            with self.subTest(heading=heading):
                plan.write_text(f"### {heading} 1: First\nfirst task\n### {heading} 2: Second\nsecond task\n")
                result = subprocess.run(["bash", script, plan, "1", output],
                                        capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("first task", output.read_text())
                self.assertNotIn("second task", output.read_text())

    def test_etf_overlap_runs_with_the_documented_arguments(self):
        skill = ROOT / "skills/portfolio-check"
        instructions = (skill / "SKILL.md").read_text()
        command = next(line for line in instructions.splitlines() if "scripts/overlap.py examples/" in line)
        result = subprocess.run(command.split(), cwd=skill, capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("35,000,000원", result.stdout)
        self.assertIn("펼친 종목 21개", result.stdout)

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
