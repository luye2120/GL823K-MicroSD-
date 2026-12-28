"""Test 01 — the delivered .eprj3 is an independent, populated EasyEDA project.

Standard library only. Run from any directory:
    python -m unittest discover -s tests -p "test_*.py" -v
"""
from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "hardware" / "GL823K_MicroSD_Redraw"


class ProjectAndArtifactsTest(unittest.TestCase):
    def test_01_artifact_sha256_manifest(self):
        manifest = json.loads((ROOT / "evidence" / "artifact_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "gl823k-redraw-artifact-manifest-v1")
        self.assertGreaterEqual(len(manifest["files"]), 15)
        for entry in manifest["files"]:
            p = ROOT / entry["path"]
            with self.subTest(path=entry["path"]):
                self.assertTrue(p.is_file())
                self.assertEqual(p.stat().st_size, entry["bytes"])
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), entry["sha256"])

    def test_02_new_project_manifest_and_naming(self):
        manifests = list(PROJECT.glob("*.eprj3"))
        self.assertEqual(len(manifests), 1)
        m = json.loads(manifests[0].read_text(encoding="utf-8"))
        self.assertEqual(m["name"], "GL823K MicroSD读卡器重画｜嘉立创EDA AI生态热身赛")
        self.assertIn("从空白工程开始", m["content"])
        self.assertIn("原始工程只读", m["content"])
        self.assertEqual(m["format"], "folder")
        self.assertEqual(m["created_at"], "2026-12-26 22:00:05")
        profile = m["profile"]
        self.assertEqual([b["title"] for b in profile["boards"].values()], ["GL823K_MicroSD_Reader"])
        self.assertEqual([s["name"] for s in profile["schematics"].values()], ["GL823K_MicroSD_Core"])
        self.assertEqual([s["title"] for s in profile["sheets"].values()], ["P1_3V3"])
        self.assertEqual([p["title"] for p in profile["pcbs"].values()], ["GL823K_MicroSD_PCB"])

    def test_03_compiled_schematic_and_pcb_sources_exist(self):
        sch = list(PROJECT.rglob("*.esch2"))
        pcb = list(PROJECT.rglob("*.epcb2"))
        self.assertEqual(len(sch), 1)
        self.assertEqual(len(pcb), 1)
        self.assertEqual(sch[0].name, "P1_3V3.esch2")
        self.assertEqual(pcb[0].name, "GL823K_MicroSD_PCB.epcb2")
        self.assertGreater(sch[0].stat().st_size, 300_000)
        self.assertGreater(pcb[0].stat().st_size, 300_000)
        self.assertTrue(sch[0].read_text(encoding="utf-8").startswith('{"type":"DOCHEAD"'))
        self.assertTrue(pcb[0].read_text(encoding="utf-8").startswith('{"type":"DOCHEAD"'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
