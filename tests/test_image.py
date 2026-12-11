"""Guard the desktop-enabled deployment image without network access."""
from pathlib import Path
import unittest


class ImageTests(unittest.TestCase):
    def test_base_image_is_a_pinned_official_desktop_release(self):
        dockerfile = Path(__file__).resolve().parents[1] / "Dockerfile"
        base_images = [
            line.split()[1]
            for line in dockerfile.read_text().splitlines()
            if line.strip().upper().startswith("FROM ")
        ]
        self.assertEqual(len(base_images), 1)
        self.assertRegex(
            base_images[0],
            r"^nousresearch/hermes-agent:v\d+\.\d+\.\d+-desktop$",
        )


if __name__ == "__main__":
    unittest.main()
