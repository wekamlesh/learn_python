"""Test the installed artifact without importing from the checkout."""
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory

package = Path(__file__).resolve().parents[1] / "23_packaging"
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    run(["uv", "build", "--wheel", package, "--out-dir", root], cwd=root, check=True)
    wheel, = root.glob("*.whl")
    run(["uv", "venv", "--python", sys.executable, "env"], cwd=root, check=True)
    bin_dir = root / "env/bin"
    run(["uv", "pip", "install", "--python", bin_dir / "python", wheel], cwd=root, check=True)
    output = check_output([bin_dir / "course-label", "Demo"], cwd=root, text=True)
    if output.strip() != "build/demo":
        raise RuntimeError(f"Unexpected CLI output {output!r}")
    print("Installed CLI passed")
