"""Test 04 — the opened Agent action source is genuine, complete and matches its raw returns.

This is an offline provenance check of 43 recorded JS payloads + 43 CLI returns.
It does not rerun proprietary EasyEDA and does not authenticate filesystem mtimes.
"""
from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENT = ROOT / "agent"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read_record(p: Path) -> str:
    b = p.read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8-sig")


class AgentSourceProvenanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.prov = json.loads((AGENT / "provenance.json").read_text(encoding="utf-8"))
        cls.rows = cls.prov["scripts"]
        cls.by_name = {r["name"]: r for r in cls.rows}

    def raw_value(self, raw_name: str):
        return json.loads(read_record(AGENT / "raw_returns" / raw_name))["value"]

    def test_01_all_43_recorded_scripts_and_43_raw_returns_are_public_and_hash_match(self):
        self.assertEqual(self.prov["schema"], "gl823k-agent-action-provenance-v1")
        self.assertEqual(self.prov["script_count"], 43)
        self.assertEqual(self.prov["raw_return_count"], 43)
        self.assertEqual(len(self.rows), 43)
        self.assertEqual([r["order"] for r in self.rows], list(range(1, 44)))
        self.assertEqual(len({r["name"] for r in self.rows}), 43)
        public_scripts = sorted(p.name for p in (AGENT / "scripts").glob("*.js"))
        public_raw = sorted(p.name for p in (AGENT / "raw_returns").glob("*.txt"))
        self.assertEqual(public_scripts, sorted(r["name"] for r in self.rows))
        self.assertEqual(public_raw, sorted(Path(r["raw_public_path"]).name for r in self.rows))
        for row in self.rows:
            with self.subTest(script=row["name"]):
                p = ROOT / row["public_path"]
                q = ROOT / row["raw_public_path"]
                self.assertEqual(sha256(p), row["public_sha256"])
                self.assertEqual(sha256(q), row["raw_public_sha256"])
                self.assertEqual(row["raw_ok"], True)
                self.assertEqual(row["original_modified_local"][:10], "2026-12-26")
                self.assertEqual(row["raw_original_modified_local"][:10], "2026-12-26")

    def test_02_redactions_are_minimal_declared_and_no_original_identifier_leaks(self):
        self.assertEqual([r["name"] for r in self.rows if r["sanitized"]], ["export_manufacturing.js"])
        redacted_raw = [Path(r["raw_public_path"]).name for r in self.rows if r["raw_sanitized"]]
        self.assertEqual(sorted(redacted_raw), ["create_project_result.txt", "list_projects_raw.txt"])
        exp = (AGENT / "scripts" / "export_manufacturing.js").read_text(encoding="utf-8")
        self.assertIn("<WORKSPACE>/06_delivery/可制造资料/", exp)
        self.assertIn("pcb_ManufactureData.get3DFile", exp)
        self.assertNotIn("D:/GL823K_Redraw_20261226", exp)
        create_raw = read_record(AGENT / "raw_returns" / "create_project_result.txt")
        self.assertIn("<REDACTED_TEAM_UUID>", create_raw)
        self.assertNotIn("0819f05c4eef4c71ace90d822a990e87", create_raw)
        list_raw = read_record(AGENT / "raw_returns" / "list_projects_raw.txt")
        self.assertIn("<EDA_PROJECTS_DIR>", list_raw)
        self.assertNotRegex(list_raw, r"[A-Za-z]:\\\\")

    def test_03_real_api_calls_present_not_stubs_and_critical_errors_are_in_raw_return(self):
        expected_tokens = {
            "create_project.js": "eda.dmt_Project.createProject",
            "add_u1.js": "eda.sch_SourcePrimitiveComponent.add",
            "wire_u1.js": "eda.sch_SourcePrimitiveWire.add",
            "wire_j1.js": "eda.sch_SourcePin.setNoConnect",
            "sch_drc_probe.js": "eda.sch_Drc.check",
            "rebuild_wires_on_grid.js": "eda.sch_SourcePrimitiveWire.remove",
            "import_changes.js": "eda.pcb_Document.importChanges(undefined,true)",
            "pcb_start_autolayout.js": "eda.pcb_Document.startAutoLayout",
            "pcb_start_autoroute.js": "eda.pcb_Document.startAutoRouting",
            "pcb_create_outline.js": "eda.pcb_PrimitivePolyline.create('',11,poly,10,false)",
            "pcb_start_autoroute_retry.js": "eda.pcb_Document.startAutoRouting",
            "pcb_poll_autoroute.js": "eda.pcb_Document.getAutoJobLog('autoroute-3')",
            "pcb_add_ground_pour.js": "eda.pcb_PrimitivePour.rebuildAllCopperRegions()",
            "pcb_drc_after_pour.js": "eda.pcb_Drc.checkDetailed({includeGroups:true})",
            "pcb_capture_3d.js": "eda.dmt_EditorControl.getCurrentRenderedAreaImage",
            "export_manufacturing.js": "eda.pcb_ManufactureData.getGerberFile",
            "final_verify_design.js": "eda.pcb_PrimitiveLine.getAll()",
        }
        for script, token in expected_tokens.items():
            with self.subTest(script=script, token=token):
                text = (AGENT / "scripts" / script).read_text(encoding="utf-8")
                self.assertIn(token, text)
        create = json.loads(read_record(AGENT / "raw_returns" / "create_project_result.txt"))
        self.assertTrue(create["ok"])
        self.assertEqual(create["value"]["t0"], "2026-12-26T14:00:05.890Z")
        self.assertEqual(len(create["value"]["projectId"]), 64)
        first_check = self.raw_value("sch_drc_probe_raw.txt")
        self.assertEqual(first_check["n"], 32)
        self.assertTrue(all(x["type"] == "warn" and x["rule"] == "NETOBJECTONGRID" for x in first_check["drc"]))
        self.assertEqual(self.raw_value("snap_netlabels_to_grid_raw.txt")["drcN"], 30)
        rebuild = self.raw_value("rebuild_wires_on_grid_raw.txt")
        self.assertEqual(rebuild["drcN"], 0)
        self.assertEqual(rebuild["comps"], 12)
        self.assertEqual(len(rebuild["netNames"]), 15)
        imported = self.raw_value("import_changes_raw.txt")
        self.assertTrue(imported["imported"])
        self.assertEqual(len(imported["comps"]), 12)
        self.assertEqual(imported["ratlines"]["total"], 37)
        first_route = self.raw_value("pcb_start_autoroute_raw.txt")
        self.assertIn("自动布线作业启动失败", first_route["err"])
        self.assertNotIn("job", first_route)
        self.assertEqual(self.raw_value("pcb_start_autolayout_raw.txt")["job"]["jobId"], "autoroute-1")
        self.assertEqual(self.raw_value("pcb_layout_status_zoom_raw.txt")["status"]["state"], "completed")
        self.assertEqual(self.raw_value("pcb_start_autoroute_retry_raw.txt")["job"]["jobId"], "autoroute-3")
        outline = self.raw_value("pcb_create_outline_raw.txt")["created"]
        self.assertEqual((outline["layer"], outline["width"], outline["type"]), (11, 10, "Polyline"))

    def test_04_route_pour_drc_and_export_counts_match_frozen_evidence(self):
        route = self.raw_value("pcb_poll_autoroute_raw.txt")
        self.assertEqual(route["status"], {"jobId": "autoroute-3", "state": "completed", "progress": 100})
        self.assertEqual(len(route["tracks"]), 143)
        self.assertEqual(sum(t["layer"] == 1 for t in route["tracks"]), 128)
        self.assertEqual(sum(t["layer"] == 2 for t in route["tracks"]), 15)
        self.assertEqual(route["vias"], 9)
        self.assertEqual(route["ratlines"]["total"], 0)
        pour = self.raw_value("pcb_add_ground_pour_raw.txt")
        self.assertTrue(pour["save1"] and pour["save2"])
        self.assertEqual(pour["pouredN"], 1)
        self.assertEqual(pour["rat"], 0)
        drc = self.raw_value("pcb_drc_after_pour_raw.txt")
        self.assertEqual(drc["drc"]["state"], "passed")
        self.assertEqual(drc["drc"]["totalCount"], 0)
        self.assertEqual(len(drc["drc"]["groups"]), 8)
        self.assertTrue(all(g["count"] == 0 for g in drc["drc"]["groups"]))
        self.assertEqual((drc["lines"], drc["vias"], drc["ratlines"]["total"]), (143, 9, 0))
        final = self.raw_value("final_verify_design_raw.txt")
        self.assertEqual((final["trackCount"], final["viaCount"], final["padCount"]), (143, 9, 53))
        self.assertEqual(final["trackLayers"], {"1": 128, "2": 15})
        self.assertEqual(final["ratlines"]["total"], 0)
        self.assertEqual(final["cachedDrc"]["state"], "passed")
        self.assertEqual(final["cachedDrc"]["totalCount"], 0)
        self.assertEqual(final["pours"][0]["net"], "GND")
        self.assertEqual(final["pours"][0]["fill"], "solid")
        self.assertEqual(final["outline"][0]["layer"], 11)
        exports = self.raw_value("export_manufacturing_raw.txt")["exports"]
        self.assertEqual(len(exports), 6)
        self.assertTrue(all(v["saved"] is True and v["size"] > 0 for v in exports.values()))
        self.assertEqual(exports["GL823K_MicroSD_Redraw_3D.step"]["size"], 11418749)

    def test_05_manifest_and_opened_markdown_do_not_claim_git_was_historical(self):
        note = self.prov["note"].lower()
        self.assertIn("not an authenticated third-party timestamp", note)
        agent_readme = (AGENT / "README.md").read_text(encoding="utf-8")
        self.assertIn("不是事后编写的示例", agent_readme)
        self.assertIn("GitHub时间戳从2026-12-28才存在", agent_readme)
        root_readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("agent/scripts", root_readme)
        self.assertNotIn("原始**AI操作脚本与返回**是内部审计材料", root_readme)
        self.assertTrue(any("审核" in m for m in [root_readme]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
