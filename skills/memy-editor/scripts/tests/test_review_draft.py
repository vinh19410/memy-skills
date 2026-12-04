import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("rv", Path(__file__).resolve().parents[1] / "review-draft.py")
rv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rv)

W, H = 1080, 1920


def layer(name, start, end, box):
    return {"name": name, "track": 1, "start": start, "end": end, "box": box}


class TextIssuesTest(unittest.TestCase):
    def kinds(self, layers):
        return [i["kind"] for i in rv.text_issues(layers, W, H)]

    def test_overlap_same_time_is_error(self):
        out = rv.text_issues([layer("label_0.png", 0, 3, [100, 200, 900, 300]),
                              layer("kw_A1.png", 1, 4, [100, 280, 900, 420])], W, H)
        self.assertEqual(out[0]["kind"], "chu_de_nhau")
        self.assertEqual(out[0]["level"], "ERROR")

    def test_no_overlap_when_times_differ_or_boxes_apart(self):
        self.assertEqual(self.kinds([layer("a.png", 0, 2, [100, 200, 900, 300]),
                                     layer("b.png", 2, 4, [100, 200, 900, 300])]), [])
        self.assertEqual(self.kinds([layer("a.png", 0, 2, [100, 200, 900, 300]),
                                     layer("b.png", 0, 2, [100, 304, 900, 400])]), [])

    def test_safe_zones(self):
        self.assertIn("ra_ngoai_khung", self.kinds([layer("a.png", 0, 1, [-60, 300, 900, 400])]))
        self.assertIn("vung_nut_tiktok_duoi", self.kinds([layer("a.png", 0, 1, [200, 1500, 800, 1650])]))
        self.assertEqual(self.kinds([layer("note.png", 0, 1, [200, 1840, 880, 1900])]), [])
        self.assertIn("cot_nut_tiktok_phai", self.kinds([layer("a.png", 0, 1, [700, 1000, 1000, 1100])]))


class AudioIssuesTest(unittest.TestCase):
    def draft(self, sfx_at):
        return {"duration": 10_000_000,
                "materials": {"audios": [{"id": "s", "path": "/w/sfx/pop.wav"}]},
                "tracks": [{"type": "audio", "segments": [
                    {"material_id": "s", "target_timerange": {"start": int(sfx_at * 1e6), "duration": 100000}}]}]}

    def scenes(self, *spans):
        return [{"start": a, "end": b, "src": "x.mov", "in": 0, "volume": 0, "is_photo": False} for a, b in spans]

    def test_sfx_far_from_any_mark(self):
        main = self.scenes((0, 5), (5, 10))
        kinds = [i["kind"] for i in rv.audio_issues(self.draft(7.5), [], main, 9.5)]
        self.assertIn("sfx_khong_co_hinh", kinds)
        kinds = [i["kind"] for i in rv.audio_issues(self.draft(4.9), [], main, 9.5)]
        self.assertNotIn("sfx_khong_co_hinh", kinds)

    def test_voice_cut_and_black_gap(self):
        kinds = [i["kind"] for i in rv.audio_issues(self.draft(0), [], self.scenes((0, 4), (4.5, 10)), 10.4)]
        self.assertIn("voice_bi_cat", kinds)
        self.assertIn("man_hinh_den", kinds)

    def test_words_between(self):
        words = [("a", 0.1), ("b", 1.0), ("c", 2.0)]
        self.assertEqual(rv.words_between(words, 0.5, 2.0), "b")


if __name__ == "__main__":
    unittest.main()
