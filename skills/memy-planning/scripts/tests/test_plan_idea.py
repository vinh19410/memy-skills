import importlib.util
import pathlib
import unittest

spec = importlib.util.spec_from_file_location("plan_idea", pathlib.Path(__file__).parents[1] / "plan-idea.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

HEAD = ["Mã bài", "Mã ý tưởng", "Tiêu đề / Hook", "Kênh", "Loại content", "Định dạng", "Người phụ trách",
        "Trạng thái", "Bài liên quan kênh kia (cross-promo)", "Ghi chú", "Cảnh báo (tự động)"]


class PlanIdeaTest(unittest.TestCase):
    def test_norm_code(self):
        for raw in ("Y011", "y11", "11", " Y0011 "):
            self.assertEqual(m.norm_code(raw), "Y011")
        with self.assertRaises(SystemExit):
            m.norm_code("B011")

    def test_guess_format(self):
        self.assertEqual(m.guess_format({"Outline": "Ảnh 1: Hook\nẢnh 2: ..."}), "Ảnh cuộn (carousel)")
        self.assertEqual(m.guess_format({"Loại content": "Daily life"}), "Video vlog")
        self.assertEqual(m.guess_format({"Loại content": "Hướng dẫn"}), "Video nói trực tiếp")

    def test_two_channels_cross_link(self):
        idea = {"Mã ý tưởng": "Y011", "Ý tưởng / Chủ đề": "Chủ đề", "Hook / Tiêu đề": "Hook",
                "Hợp kênh": "Cả 3 kênh", "Loại content": "Sharing / Kinh nghiệm", "Kịch bản (< 60s)": "x",
                "Cross-promo (dẫn qua kênh kia thế nào)": "dẫn chéo"}
        rows = m.build_rows(idea, m.CHANNELS["Cả 3 kênh"], 22, "Video vlog", HEAD)
        self.assertEqual([r["Mã bài"] for r in rows], ["B022", "B023"])
        self.assertEqual(rows[0]["Bài liên quan kênh kia (cross-promo)"], "B023")
        self.assertEqual(rows[1]["Bài liên quan kênh kia (cross-promo)"], "B022")
        self.assertEqual(rows[0]["Trạng thái"], "2. Viết script")
        self.assertIn("FB: đăng lại", rows[0]["Ghi chú"])

    def test_single_channel_falls_back_to_topic(self):
        idea = {"Mã ý tưởng": "Y013", "Ý tưởng / Chủ đề": "Chủ đề", "Hợp kênh": "Chỉ Mẹ Mỹ Mét Rưỡi"}
        (row,) = m.build_rows(idea, [m.MET_RUOI], 1, "Video vlog", HEAD)
        self.assertEqual((row["Mã bài"], row["Tiêu đề / Hook"], row["Trạng thái"]), ("B001", "Chủ đề", "1. Ý tưởng"))
        self.assertEqual(row["Bài liên quan kênh kia (cross-promo)"], "")


if __name__ == "__main__":
    unittest.main()
