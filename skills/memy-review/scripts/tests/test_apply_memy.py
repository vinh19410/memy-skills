import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


mod = load("apply_memy", "apply-memy.py")
ov = load("own_voice", "own-voice.py")


class ApplyMemyTest(unittest.TestCase):
    def make(self, root: Path) -> Path:
        (root / "video" / "styles").mkdir(parents=True)
        (root / "video" / "scenes").mkdir(parents=True)
        (root / "video" / "styles" / "fresh.css").write_text(".a{}\n", encoding="utf-8")
        js = "\n// --\n".join(old for old, _ in mod.JS_EDITS)
        (root / "video" / "scenes" / "farm-scenes.js").write_text(js, encoding="utf-8")
        story = {"voice": {"engine": "own-recording"}, "timeline": {"duration": 40},
                 "cues": [{"sfx": "page", "vol": 0.4}, {"sfx": "chime", "vol": 0.35}]}
        (root / "story.json").write_text(json.dumps(story), encoding="utf-8")
        return root

    def test_apply_is_idempotent(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.make(Path(t))
            first = mod.apply(p, 52)
            self.assertEqual(len(first), 4)
            self.assertEqual(mod.apply(p, 52), [])
            css = (p / "video/styles/fresh.css").read_text(encoding="utf-8")
            self.assertEqual(css.count(mod.MARKER), 1)
            js = (p / "video/scenes/farm-scenes.js").read_text(encoding="utf-8")
            self.assertEqual(js.count(mod.JS_MARKER), 1)
            self.assertIn("s.fullBleed", js)
            s = json.loads((p / "story.json").read_text(encoding="utf-8"))
            self.assertEqual(s["voice"], {"engine": "own-recording"})
            self.assertEqual(s["timeline"]["duration"], 52)
            self.assertEqual(s["cues"][0], {"sfx": "page", "vol": 0.9, "gain": "in_band"})
            self.assertEqual(s["cues"][1]["vol"], 0.35)

    def test_changed_upstream_js_stops(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.make(Path(t))
            (p / "video/scenes/farm-scenes.js").write_text("// rewritten upstream\n", encoding="utf-8")
            with self.assertRaises(SystemExit):
                mod.apply(p, 52)

    def test_missing_css_stops(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(SystemExit):
                mod.apply(Path(t), 52)


class OwnVoiceTest(unittest.TestCase):
    def test_gap_inside_scene_stops_before_cutting(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            (p / "transcript").mkdir()
            words = [{"text": f"w{i}", "start_ms": i * 300, "end_ms": i * 300 + 250} for i in range(10)]
            (p / "transcript" / "audio.words.json").write_text(json.dumps({"words": words}), encoding="utf-8")
            smap = {"scenes": [{"id": "s01", "lines": [[0, 2], [5, 7]]}]}
            with self.assertRaises(SystemExit):
                ov.build(p, p / "audio.m4a", smap, 1.3)

    def test_missing_transcript_stops(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(SystemExit):
                ov.build(Path(t), Path(t) / "audio.m4a", {"scenes": []}, 1.3)


if __name__ == "__main__":
    unittest.main()
