# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(run(E)["interfaces"][0]["flags"],[])
    def test_down(self):
        self.assertIn("carrier_down",run(E)["interfaces"][1]["flags"])
    def test_errors(self):
        self.assertIn("historical_errors_or_drops",run(E)["interfaces"][1]["flags"])
    def test_half(self):
        d=copy.deepcopy(E);d["interfaces"][0]["duplex"]="half";self.assertIn("half_duplex",run(d)["interfaces"][0]["flags"])
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,interfaces=E["interfaces"]*2))
    def test_collector(self):
        from core import collect
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"demo";p.mkdir();(p/"carrier").write_text("1");(p/"speed").write_text("10000");self.assertEqual(collect(Path(td))["interfaces"][0]["speed_mbps"],10000)
