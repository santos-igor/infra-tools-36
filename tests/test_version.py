import pathlib
import re
import unittest

import tools

ROOT = pathlib.Path(__file__).resolve().parent.parent


class VersionTest(unittest.TestCase):
    def test_package_version_matches_pyproject(self):
        text = (ROOT / "pyproject.toml").read_text()
        version = re.search(r'^version = "([^"]+)"', text, re.M).group(1)
        if tools.__version__ != version:
            self.fail(f"version mismatch: pyproject.toml {version}, tools/__init__.py {tools.__version__}")


if __name__ == "__main__":
    unittest.main()
