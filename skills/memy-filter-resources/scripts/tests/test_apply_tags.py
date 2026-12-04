"""Kiểm tra đặt tên và xem trước / áp dụng / hoàn tác của apply-tags.py."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "apply-tags.py"
spec = importlib.util.spec_from_file_location("apply_tags", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class NameTest(unittest.TestCase):
    def test_new_name(self):
        self.assertEqual(mod.new_name("IMG_1.HEIC", ["Y014", "Y011"]), "Y011-Y014_IMG_1.HEIC")
        self.assertEqual(mod.new_name("Y013.MOV", ["Y014"]), "Y013-Y014.MOV")
        self.assertEqual(mod.new_name("Y011_IMG_2.MOV", ["Y011"]), "Y011_IMG_2.MOV")
        self.assertEqual(mod.new_name("IMG_8310 2.MOV", ["Y011"]), "Y011_IMG_8310 2.MOV")
        self.assertEqual(mod.new_name("IMG_7.MOV", ["COMMON"]), "COMMON_IMG_7.MOV")
        self.assertEqual(mod.new_name("COMMON_IMG_7.MOV", ["Y015"]), "Y015_IMG_7.MOV")
        self.assertEqual(mod.new_name("Y011_IMG_7.MOV", ["COMMON"]), "Y011_IMG_7.MOV")


class FlowTest(unittest.TestCase):
    def run_script(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)

    def test_apply_and_undo(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "raw"
            d.mkdir()
            for n in ("IMG_1.HEIC", "Y013.MOV"):
                (d / n).touch()
            m = Path(tmp) / "m.json"
            m.write_text(json.dumps({"IMG_1.HEIC": ["Y011"], "Y013.MOV": ["Y014"]}))
            self.run_script(str(m), "--dir", str(d))
            self.assertTrue((d / "IMG_1.HEIC").exists(), "xem trước không được đổi tên")
            self.assertEqual(self.run_script(str(m), "--dir", str(d), "--apply").returncode, 0)
            self.assertEqual(sorted(p.name for p in d.iterdir() if not p.name.startswith(".")),
                             ["Y011_IMG_1.HEIC", "Y013-Y014.MOV"])
            self.run_script("--undo", "--dir", str(d))
            self.assertEqual(sorted(p.name for p in d.iterdir() if not p.name.startswith(".")),
                             ["IMG_1.HEIC", "Y013.MOV"])

    def test_bad_code_stops_whole_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "A.MOV").touch()
            (d / "B.MOV").touch()
            m = d / "m.json"
            m.write_text(json.dumps({"A.MOV": ["Y001"], "B.MOV": ["X1"]}))
            r = self.run_script(str(m), "--dir", str(d), "--apply")
            self.assertNotEqual(r.returncode, 0)
            self.assertTrue((d / "A.MOV").exists())


if __name__ == "__main__":
    unittest.main()
