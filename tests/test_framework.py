import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.validate_framework import validate_framework


class ValidateFrameworkTests(unittest.TestCase):
    def test_accepts_complete_framework_with_existing_local_links(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            for relative_path in (
                "README.md",
                ".github/copilot-instructions.md",
                "docs/sdlc/lifecycle.md",
                "docs/sdlc/architecture.md",
                "docs/sdlc/coding-standards.md",
                "docs/sdlc/testing.md",
                "docs/sdlc/security.md",
                "docs/sdlc/delivery-operations.md",
            ):
                path = root / relative_path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("content", encoding="utf-8")

            readme = root / "README.md"
            readme.write_text("[Lifecycle](docs/sdlc/lifecycle.md)", encoding="utf-8")

            self.assertEqual(validate_framework(root), [])

    def test_reports_missing_required_file_and_broken_link(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "README.md").write_text(
                "[Missing](docs/not-found.md)", encoding="utf-8"
            )

            errors = validate_framework(root)

            self.assertTrue(any("Missing required file" in error for error in errors))
            self.assertTrue(any("Broken local link" in error for error in errors))


if __name__ == "__main__":
    unittest.main()

