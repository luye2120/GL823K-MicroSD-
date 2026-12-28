"""Test 03 — manufacturing exports are structurally readable and media QC is recorded.

Offline checks only. Export structure is not a fabrication sign-off; media tests
use the AS-RUN QA record from the released 110 s master (MP4s are linked
publicly, not duplicated inside this git repository).
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M = ROOT / "manufacturing"


def srt_ms(t: str) -> int:
    h, m, rest = t.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600000 + int(m) * 60000 + int(sec) * 1000 + int(ms)


class ManufacturingAndDeliveryQCTest(unittest.TestCase):
    def test_01_gerber_archive_crc_and_layer_set(self):
        with zipfile.ZipFile(M / "GL823K_MicroSD_Redraw_Gerber.zip") as z:
            self.assertIsNone(z.testzip())
            names = z.namelist()
        self.assertEqual(len(names), 14)
        for required in ["Gerber_TopLayer.GTL", "Gerber_BottomLayer.GBL", "Gerber_TopSilkscreenLayer.GTO",
                         "Gerber_TopSolderMaskLayer.GTS", "Gerber_TopPasteMaskLayer.GTP",
                         "Gerber_BoardOutlineLayer.GKO", "Gerber_DrillDrawingLayer.GDD",
                         "Drill_PTH_Through.DRL", "Drill_NPTH_Through.DRL", "Drill_PTH_Through_Via.DRL"]:
            self.assertIn(required, names)

    def test_02_step_is_populated_3d_export_not_only_board_outline(self):
        p = M / "GL823K_MicroSD_Redraw_3D.step"
        self.assertGreater(p.stat().st_size, 10_000_000)
        text = p.read_text(encoding="utf-8", errors="ignore")
        self.assertTrue(text.startswith("ISO-10303-21;"))
        self.assertIn("Designed by EasyEDA Pro", text[:1200])
        self.assertGreaterEqual(text.count("MANIFOLD_SOLID_BREP"), 30, "contains multiple solids incl component models")
        self.assertTrue(text.rstrip().endswith("END-ISO-10303-21;"))

    def test_03_bom_xlsx_and_position_are_readable(self):
        xlsx = M / "GL823K_MicroSD_Redraw_BOM.xlsx"
        with zipfile.ZipFile(xlsx) as z:
            self.assertIn("xl/workbook.xml", z.namelist())
            self.assertIsNone(z.testzip())
        pos = list(csv.DictReader(io.StringIO((M / "GL823K_MicroSD_Redraw_Pos.csv").read_bytes().decode("utf-16")), delimiter="\t"))
        self.assertEqual(len(pos), 12)
        self.assertEqual(sorted(r["Designator"] for r in pos), sorted(["C1","C2","C3","C4","C5","J1","J2","LED1","LED2","R1","R2","U1"]))
        self.assertTrue(all(r["Layer"] == "T" for r in pos))

    def test_04_recorded_media_qc_both_versions_identical_video_and_clean_decode(self):
        qa = json.loads((ROOT / "evidence" / "最终成片QA.json").read_text(encoding="utf-8"))["deliverables"]
        main, alt = [v for k, v in qa.items() if k.endswith(".mp4")]
        self.assertEqual(main["sha256"], "283d662201e140ad947d72ede3c353bf7065811c114363a783ba8c68554a8e98")
        self.assertEqual(alt["sha256"], "03032ee1f6ec99f34ab571302d3d903f70ad1428f779b2d64d55aaaeaf19e06e")
        self.assertEqual(main["stream_sha256"]["v:0"], alt["stream_sha256"]["v:0"])
        self.assertEqual(main["stream_sha256"]["v:0"], "cdf70a66c87e017bdf4b33953343eb99691de59590a7160c78b75fe11ca8738e")
        self.assertNotEqual(main["stream_sha256"]["a:0"], alt["stream_sha256"]["a:0"])
        for rec in (main, alt):
            self.assertEqual(rec["full_decode_exit"], 0)
            self.assertEqual(rec["decode_error_bytes"], 0)
            self.assertEqual(rec["blackdetect_segments"], [])
            self.assertEqual(rec["silencedetect_le_-45dB_ge_0.35s"], [])
            streams = {s["codec_type"]: s for s in rec["ffprobe"]["streams"]}
            self.assertEqual(streams["video"]["width"], 1080)
            self.assertEqual(streams["video"]["height"], 1920)
            self.assertEqual(streams["video"]["r_frame_rate"], "24/1")
            self.assertEqual(int(streams["video"]["nb_read_frames"]), 2640)
            self.assertEqual(float(rec["ffprobe"]["format"]["duration"]), 110.0)
            self.assertEqual(streams["audio"]["codec_name"], "aac")
            self.assertEqual(int(streams["audio"]["sample_rate"]), 48000)
        self.assertLessEqual(main["ebur128_summary"]["true_peak_dBFS"], -1.0)
        self.assertLessEqual(alt["ebur128_summary"]["true_peak_dBFS"], -1.0)

    def test_05_srt_25_cues_ordered_nonoverlap_and_hash_matches_manifest(self):
        p = ROOT / "video" / "GL823K_Redraw_110s_字幕.srt"
        blocks = re.split(r"\n\s*\n", p.read_text(encoding="utf-8").strip())
        cues = []
        for i, b in enumerate(blocks, 1):
            lines = b.splitlines()
            self.assertEqual(int(lines[0]), i)
            a, z = lines[1].split(" --> ")
            cues.append((srt_ms(a), srt_ms(z), "\n".join(lines[2:])))
        self.assertEqual(len(cues), 25)
        self.assertEqual(cues[0][0], 385)
        self.assertEqual(cues[-1][1], 106000)
        self.assertTrue(all(a < z <= 110000 for a, z, _ in cues))
        self.assertTrue(all(cues[i][1] <= cues[i + 1][0] for i in range(len(cues) - 1)))
        manifest = json.loads((ROOT / "evidence" / "artifact_manifest.json").read_text(encoding="utf-8"))
        ok = next(v for v in manifest["files"] if v["path"] == "video/GL823K_Redraw_110s_字幕.srt")
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), ok["sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
