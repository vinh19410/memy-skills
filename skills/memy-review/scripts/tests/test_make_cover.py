import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("make_cover", HERE.parent / "make-cover.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class MakeCoverTest(unittest.TestCase):
    def test_fills_every_placeholder_and_escapes(self):
        page = mod.build_html("assets/media/a.jpg", "Sữa dưỡng", "Johnson's", "Dịu <nhẹ>", "40%", 1.1)
        self.assertNotIn("{{", page)
        self.assertIn("Sữa dưỡng", page)
        self.assertIn("Johnson&#x27;s", page)
        self.assertIn("Dịu &lt;nhẹ&gt;", page)
        self.assertIn("object-position:40% 50%", page)
        self.assertIn("scale(1.1)", page)
        self.assertIn("window.renderFrame", page)


if __name__ == "__main__":
    unittest.main()
