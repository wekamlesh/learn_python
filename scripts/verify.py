"""Check course materials separately from learner exercises."""
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    subprocess.run([sys.executable, *args], cwd=ROOT, check=True)


if __name__ == "__main__":
    for builder in ("html", "doctest"):
        run("-m", "sphinx", "-W", "--keep-going", "-b", builder, "docs", f"docs/_build/{builder}")
    run("scripts/check_lessons.py")
    run("-m", "pytest", "-q", "17_testing", "25_service")
