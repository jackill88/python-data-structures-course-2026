"""Copy course markdown into flet_app/assets/course for offline Android builds."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

FLET_APP_DIR = Path(__file__).resolve().parent
REPO_ROOT = FLET_APP_DIR.parent
ASSETS_COURSE = FLET_APP_DIR / "assets" / "course"
MODULE_PATTERN = re.compile(r"^(\d{2})_.+$")


def _copy_markdown(src: Path, dst: Path) -> None:
    if src.is_file() and src.suffix.lower() == ".md":
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def prepare_assets() -> None:
    if ASSETS_COURSE.exists():
        shutil.rmtree(ASSETS_COURSE)
    ASSETS_COURSE.mkdir(parents=True)

    root_readme = REPO_ROOT / "README.md"
    if root_readme.is_file():
        _copy_markdown(root_readme, ASSETS_COURSE / "README.md")

    for module_dir in sorted(REPO_ROOT.iterdir()):
        if not module_dir.is_dir() or not MODULE_PATTERN.match(module_dir.name):
            continue

        rel = module_dir.relative_to(REPO_ROOT)
        dest_module = ASSETS_COURSE / rel

        readme = module_dir / "README.md"
        if readme.is_file():
            _copy_markdown(readme, dest_module / "README.md")

        theory_dir = module_dir / "theory"
        if theory_dir.is_dir():
            for path in sorted(theory_dir.glob("*.md")):
                _copy_markdown(path, dest_module / "theory" / path.name)

        quizzes_dir = module_dir / "quizzes"
        if quizzes_dir.is_dir():
            for path in sorted(quizzes_dir.glob("*.md")):
                _copy_markdown(path, dest_module / "quizzes" / path.name)

    print(f"Course assets prepared at {ASSETS_COURSE}")


if __name__ == "__main__":
    prepare_assets()
