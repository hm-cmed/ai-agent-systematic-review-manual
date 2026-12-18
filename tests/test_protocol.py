import csv
import re
import unittest
import json

import yaml

from scripts.check_screening import ROOT, compare, load, validate

FIXTURES = ROOT / "tests" / "fixtures"


class ScreeningTests(unittest.TestCase):
    def setUp(self):
        self.req, self.a, self.b = [load(FIXTURES / f"{name}.json")
                                    for name in ("request", "a", "b")]

    def run_check(self):
        return compare(self.req, self.a, self.b)

    def test_counts_and_contradiction(self):
        report = self.run_check()
        self.assertEqual(report["n_requested"], 5)
        self.assertEqual(report["n_paired"], 4)
        self.assertEqual(report["agree"], ["S1", "S2"])
        self.assertEqual(report["disagree"], ["S3", "S4"])
        self.assertEqual(report["raw_agreement"], 0.5)
        self.assertEqual(report["pending"], [{"record_id": "S5", "missing_runs": ["sim-b"]}])
        self.assertEqual([f["record_id"] for f in report["flags"]], ["S4"])
        self.assertTrue(report["human_review_required"])

    def test_no_pairs(self):
        self.a["results"] = []
        self.b["results"] = []
        report = self.run_check()
        self.assertIsNone(report["raw_agreement"])
        self.assertEqual(report["n_pending"], 5)

    def test_agreed_unclear_and_reordered(self):
        self.b["results"].append(self.a["results"][-1])
        self.b["results"].reverse()
        self.assertEqual(self.run_check()["both_unclear"], ["S5"])

    def test_mixed_runs(self):
        for key, value in (("criteria_version", "SIM-2"), ("batch_id", "new"),
                           ("protocol_version", "0.9"), ("run_id", "sim-a"),
                           ("evaluator_id", "A"), ("run_date", "2026-02-31")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                compare(self.req, self.a, {**self.b, key: value})

    def test_blinding_and_human_fields(self):
        self.req["records"][0]["screen1_ai_a"] = "include"
        with self.assertRaises(ValueError):
            self.run_check()
        del self.req["records"][0]["screen1_ai_a"]
        self.a["results"][0]["final_decision"] = "exclude"
        with self.assertRaises(ValueError):
            self.run_check()

    def test_id_and_elements(self):
        for replacement in ({"record_id": "other"}, {"record_id": "S2"},
                            {"criteria_items_checked": {"population": "met"}},
                            {"decision": "pending"}, {"reason": " "}):
            with self.subTest(replacement=replacement), self.assertRaises(ValueError):
                rows = self.a["results"]
                compare(self.req, {**self.a, "results": [{**rows[0], **replacement}, *rows[1:]]}, self.b)

    def test_secondary_needs_fulltext_and_location(self):
        for data in (self.req, self.a, self.b):
            data["stage"] = "secondary"
        with self.assertRaises(ValueError):
            validate("request", self.req)
        for row in self.req["records"]:
            row["fulltext_ref"] = row["record_id"] + ".pdf"
        with self.assertRaises(ValueError):
            self.run_check()
        for run in (self.a, self.b):
            for row in run["results"]:
                row["source_location"] = "p. 2"
        self.assertEqual(self.run_check()["n_paired"], 4)

    def test_repeated_json_key(self):
        from scripts.check_screening import unique_object
        with self.assertRaises(ValueError):
            unique_object([("decision", "include"), ("decision", "exclude")])


class PackagingTests(unittest.TestCase):
    def test_standalone_packet(self):
        prompt = (ROOT / "CHAT_TRIAL.md").read_text(encoding="utf-8")
        packet = json.loads(prompt.split("```json")[1].split("```")[0])
        self.assertEqual(packet, load(FIXTURES / "request.json"))
        validate("request", packet)

    def test_ledger(self):
        folder = ROOT / "templates"
        for lang in ("", ".en"):
            schema = yaml.safe_load((folder / f"ledger_schema{lang}.yaml").read_text(encoding="utf-8"))
            with (folder / f"ledger{lang}.csv").open(encoding="utf-8-sig", newline="") as file:
                header = next(csv.reader(file))
            self.assertEqual(header, [i["name"] for i in schema["columns"]])
            self.assertEqual(len(header), 33)
            self.assertEqual({i["name"] for i in schema["columns"] if i["owner"] == "human"},
                             {"final_decision", "exclusion_reason_category"} |
                             {f"screen{stage}_human_{key}" for stage in (1, 2)
                              for key in ("date", "revision", "check")})

    def test_entry_and_versions(self):
        protocol = yaml.safe_load((ROOT / "protocol.yaml").read_text(encoding="utf-8"))
        skill = yaml.safe_load((ROOT / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1])
        self.assertEqual(skill["name"], "ai-agent-systematic-review-manual")
        self.assertTrue(0 < len(skill["description"]) <= 1024)
        self.assertEqual(skill["metadata"]["version"], protocol["version"])
        caps = yaml.safe_load((ROOT / protocol["capabilities"]).read_text(encoding="utf-8"))
        self.assertEqual(caps["version"], protocol["version"])
        self.assertEqual(load(FIXTURES / "request.json")["protocol_version"], protocol["version"])
        for stage in protocol["stages"].values():
            self.assertLessEqual(set(stage["after"]), set(protocol["stages"]))
        for path in (protocol["entry"], protocol["handoff"], protocol["ledger"]["schema"],
                     *(protocol["screening"][k] for k in ("request", "response", "instructions"))):
            self.assertTrue((ROOT / path).is_file(), path)
        for name in ("CLAUDE.md", "GEMINI.md"):
            self.assertEqual((ROOT / name).read_text(encoding="utf-8").strip().lstrip("@./"), "AGENTS.md")

    def test_local_links(self):
        for path in ROOT.rglob("*.md"):
            if any(p.startswith(".") and p != ".github" for p in path.relative_to(ROOT).parts):
                continue
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" not in link and not link.startswith("#"):
                    self.assertTrue((path.parent / link.split("#")[0]).exists(), f"{path}: {link}")


if __name__ == "__main__":
    unittest.main()
