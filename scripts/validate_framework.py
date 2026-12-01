from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md",
    ".github/copilot-instructions.md",
    "docs/sdlc/lifecycle.md",
    "docs/sdlc/architecture.md",
    "docs/sdlc/coding-standards.md",
    "docs/sdlc/testing.md",
    "docs/sdlc/security.md",
    "docs/sdlc/delivery-operations.md",
)
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def validate_framework(root: Path = ROOT) -> list[str]:
    errors = []

    for relative_path in REQUIRED_FILES:
        path = root / relative_path
        if not path.is_file():
            errors.append(f"Missing required file: {relative_path}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"Required file is empty: {relative_path}")

    for markdown_file in root.rglob("*.md"):
        if ".git" in markdown_file.parts:
            continue
        content = markdown_file.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK.findall(content):
            target = target.split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            target_path = (markdown_file.parent / target).resolve()
            if not target_path.is_relative_to(root.resolve()):
                errors.append(f"Link escapes repository: {markdown_file.relative_to(root)} -> {target}")
            elif not target_path.exists():
                errors.append(f"Broken local link: {markdown_file.relative_to(root)} -> {target}")

    return errors


if __name__ == "__main__":
    validation_errors = validate_framework()
    if validation_errors:
        print("\n".join(validation_errors), file=sys.stderr)
        raise SystemExit(1)
    print("Framework structure and local Markdown links are valid.")

