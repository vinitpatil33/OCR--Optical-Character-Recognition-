import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


class OCRTests(unittest.TestCase):
    def test_read_image(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "example.png"
            image = Image.new("RGB", (640, 140), "white")
            ImageDraw.Draw(image).text((25, 20), "HELLO WORLD", fill="black",
                                       font=ImageFont.load_default(size=64))
            image.save(path)
            output = subprocess.check_output([sys.executable, "ocr.py", path], text=True)
            self.assertEqual(output.strip(), "HELLO WORLD")

    def test_missing_image(self):
        result = subprocess.run([sys.executable, "ocr.py", "missing.png"], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"error:", result.stderr)
