import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("prep", Path(__file__).resolve().parents[1] / "prepare-video.py")
prep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prep)


class PrepareVideoTest(unittest.TestCase):
    def test_tags_and_names(self):
        self.assertEqual(prep.tags_of("Y011-Y014_IMG_8433.MOV"), ["Y011", "Y014"])
        self.assertEqual(prep.tags_of("Y013.MOV"), ["Y013"])
        self.assertEqual(prep.tags_of("IMG_1.MOV"), [])
        self.assertEqual(prep.bare_name("Y011-Y014_IMG_8433.MOV"), "IMG_8433.MOV")
        self.assertEqual(prep.bare_name("Y013.MOV"), "Y013.MOV")
        self.assertEqual(prep.clip_tag("Y011_IMG_7815.MOV"), "7815")
        self.assertEqual(prep.target_name(Path("Y011_IMG_7948.HEIC")), "IMG_7948.jpg")
        self.assertEqual(prep.target_name(Path("Y013.MOV")), "Y013.mov")

    def test_norm_code_and_kind(self):
        self.assertEqual(prep.norm_code("y11"), "Y011")
        self.assertEqual(prep.norm_code("14"), "Y014")
        self.assertEqual(prep.guess_kind({"Loại content": "Daily life"}), "daily")
        self.assertEqual(prep.guess_kind({"Loại content": "Review sản phẩm"}), "review")
        self.assertEqual(prep.guess_kind({"Loại content": "Sharing / Kinh nghiệm"}), "sharing")
        self.assertEqual(prep.guess_kind({"Loại content": "Interacting / Đồng cảm"}), "interacting")

    def test_format_and_template(self):
        self.assertEqual(prep.guess_format("daily"), "novoice")
        self.assertEqual(prep.guess_format("review"), "voiceover")
        self.assertEqual(prep.pick_template("sharing", "talk"), "y016-nhan-ban-the-den-trang-do")
        self.assertEqual(prep.pick_template("review", "voiceover"), "review-buzu")
        self.assertEqual(prep.pick_template("daily", "novoice"), "morning-routine-em-be-3th")
        # cặp chưa có mẫu -> mẫu cùng dạng để giữ kiểu chữ
        self.assertEqual(prep.pick_template("interacting", "talk"), "y013-daily-day-12-morning-routine")

    @unittest.skipUnless((prep.ROOT / "rule-edit-video-capcut.md").exists(), "chỉ chạy trong project kênh")
    def test_templates_exist(self):
        for tpl in set(prep.TEMPLATES.values()):
            self.assertTrue((prep.ROOT / tpl / "work").is_dir(), tpl)

    def test_slug(self):
        self.assertEqual(prep.slugify("Mất sữa vì stress, mình thử (Phần 1)"), "mat-sua-vi-stress")
        self.assertEqual(prep.slugify("Đang kích sữa"), "dang-kich-sua")

    def test_pick_files(self):
        with tempfile.TemporaryDirectory() as d:
            raw = Path(d)
            for n in ["Y011_A.MOV", "Y011-Y014_B.HEIC", "Y014_C.MOV", "COMMON_D.MOV", ".memy-tags-log.json"]:
                (raw / n).write_text("x")
            mine, common = prep.pick_files(raw, "Y014", [])
            self.assertEqual([p.name for p in mine], ["Y011-Y014_B.HEIC", "Y014_C.MOV"])
            self.assertEqual([p.name for p in common], ["COMMON_D.MOV"])
            mine, common = prep.pick_files(raw, "Y014", ["COMMON_D.MOV"])
            self.assertIn("COMMON_D.MOV", [p.name for p in mine])
            self.assertEqual(common, [])


if __name__ == "__main__":
    unittest.main()
