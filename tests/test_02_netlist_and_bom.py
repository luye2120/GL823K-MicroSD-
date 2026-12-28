"""Test 02 — exported JLCEDA netlist and BOM agree on the as-built 12-device design.

This is an offline regression of the exported EDA data, not a hardware test or
an LVS sign-off. Empty net = intentionally no-connect (J1.9).
"""
from __future__ import annotations

import csv
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NETLIST = ROOT / "manufacturing" / "GL823K_MicroSD_Redraw_Netlist.txt"
BOM = ROOT / "manufacturing" / "GL823K_MicroSD_Redraw_BOM.csv"


class NetlistAndBomTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.expected = json.loads((ROOT / "tests" / "expected_netlist.json").read_text(encoding="utf-8"))
        cls.raw = json.loads(NETLIST.read_text(encoding="utf-8-sig"))
        cls.actual = {
            c["props"]["Designator"]: {pin: rec["net"] for pin, rec in c["pinInfoMap"].items()}
            for c in cls.raw["components"].values()
        }
        cls.actual = {d: dict(sorted(p.items(), key=lambda kv: int(kv[0]))) for d, p in sorted(cls.actual.items())}
        cls.bom_text = BOM.read_bytes().decode("utf-16")
        cls.bom_rows = list(csv.DictReader(io.StringIO(cls.bom_text), delimiter="\t"))

    def test_01_netlist_has_twelve_designators_and_fifty_pin_positions(self):
        self.assertEqual(len(self.actual), 12)
        self.assertEqual(sum(len(p) for p in self.actual.values()), 50)
        self.assertEqual(sorted(self.actual), sorted(["C1","C2","C3","C4","C5","J1","J2","LED1","LED2","R1","R2","U1"]))
        self.assertEqual(self.raw["projectId"], self.expected["projectId"])
        evidence = json.loads((ROOT / "evidence" / "工程验证结果.json").read_text(encoding="utf-8"))
        self.assertEqual(self.raw["projectId"], evidence["project_id"])

    def test_02_every_pin_net_matches_golden_as_built_map(self):
        # Deliberately explicit: a mismatch names the exact designator/pin.
        for designator, expected_pins in self.expected["components"].items():
            for pin, net in expected_pins.items():
                with self.subTest(designator=designator, pin=pin):
                    self.assertEqual(self.actual[designator][pin], net)
        self.assertEqual(self.actual["J1"]["9"], "", "card-detect pin is the one intentional no-connect")
        self.assertEqual(sum(1 for p in self.actual.values() for v in p.values() if v == ""), 1)

    def test_03_fifteen_named_nets_and_key_power_paths(self):
        actual_nets: dict[str, list[str]] = {}
        for designator, pins in self.actual.items():
            for pin, net in pins.items():
                if net:
                    actual_nets.setdefault(net, []).append(f"{designator}.{pin}")
        actual_nets = {k: sorted(v) for k, v in actual_nets.items()}
        self.assertEqual(len(actual_nets), 15)
        self.assertEqual(actual_nets, self.expected["expected_nets"])
        self.assertEqual(actual_nets["PMOS"], ["C5.1", "J1.4", "U1.8"], "GL823K pin 8 feeds card VDD and its decoupler")
        self.assertEqual(actual_nets["D1"], ["J1.8", "U1.2"])
        self.assertEqual(actual_nets["DP"], ["J2.3", "U1.15"])
        self.assertEqual(actual_nets["DM"], ["J2.2", "U1.16"])
        self.assertEqual(actual_nets["V3.3"], ["C3.1", "C4.1", "LED2.1", "U1.13", "U1.9"])
        self.assertEqual(actual_nets["5V"], ["C1.1", "C2.1", "J2.1", "R2.1", "U1.10"])

    def test_04_bom_quantities_designators_and_supplier_parts(self):
        self.assertEqual(len(self.bom_rows), 8)
        self.assertEqual(sum(int(r["Quantity"]) for r in self.bom_rows), 12)
        bom_map = {}
        for r in self.bom_rows:
            for d in r["Designator"].split(","):
                self.assertNotIn(d, bom_map)
                bom_map[d] = r["Manufacturer Part"]
        self.assertEqual(sorted(bom_map), sorted(self.actual))
        netlist_mpn = {c["props"]["Designator"]: c["props"]["Manufacturer Part"] for c in self.raw["components"].values()}
        self.assertEqual(bom_map, netlist_mpn)
        self.assertEqual(bom_map["U1"], "GL823K-HCY04")
        self.assertEqual(bom_map["J1"], "XKTF-N02-G")
        self.assertEqual(bom_map["J2"], "USB-07")
        self.assertEqual(bom_map["C1"], "CL31A106KAHNNNE")
        self.assertEqual(bom_map["R1"], "0603WAF1001T5E")
        self.assertEqual(next(r for r in self.bom_rows if "U1" in r["Designator"])["Supplier Part"], "C284879")


if __name__ == "__main__":
    unittest.main(verbosity=2)
