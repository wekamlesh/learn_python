"""Replay local lesson transcripts without executing arbitrary shell commands."""
from pathlib import Path
import re
import shlex
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class LessonTests(unittest.TestCase):
    def test_article_order(self):
        for folder in sorted(ROOT.glob("[0-9][0-9]_*")):
            slug = folder.name.split("_", 1)[1]
            for path, heading in [
                (folder / "README.md", r"^## (.+)$"),
                (ROOT / "docs" / f"{slug}.rst", r"^(.+)\n-+$"),
            ]:
                with self.subTest(article=path.name, project=slug):
                    article = path.read_text()
                    self.assertEqual(re.findall(heading, article, re.M),
                                     ["Lesson", "Project", "Test"])
                    _, _, lesson, _, project, _, tests = re.split(heading, article, flags=re.M)
                    self.assertIn("example.py", lesson)
                    self.assertIn("lab.py", lesson)
                    self.assertIn("work.py", project)
                    command = f"python3 {folder.name}/check.py -v"
                    self.assertIn(f"{command} Challenge.test_example\n{command}\n",
                                  re.sub(r"(?m)^ +", "", tests))

    def test_transcripts(self):
        projects = sorted(ROOT.glob("[0-9][0-9]_*"))
        self.assertEqual([int(p.name[:2]) for p in projects], list(range(1, 26)))
        for folder in projects:
            slug = folder.name.split("_", 1)[1]
            guide = (ROOT / "docs" / f"{slug}.rst").read_text()
            readme = (folder / "README.md").read_text()
            blocks = re.findall(r"^   \$ (python3 .+)\n((?:   .+\n)+)", guide, re.M)
            scripts = ["example.py", "lab.py"]
            if int(folder.name[:2]) >= 8:
                scripts.append("lab.py")
            self.assertEqual(len(blocks), len(scripts), folder.name)
            for (command, output), script in zip(blocks, scripts):
                with self.subTest(project=slug, script=script):
                    args = shlex.split(command)
                    self.assertEqual(args[:2], ["python3", f"{folder.name}/{script}"])
                    expected = "\n".join(line[3:] for line in output.splitlines())
                    result = subprocess.run(
                        [sys.executable, str(folder / script), *args[2:]],
                        text=True, capture_output=True, timeout=15, cwd=ROOT,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout, expected + "\n")
                    if script == "lab.py":
                        self.assertIn(command, readme)
                        self.assertIn(expected, readme)
                    else:
                        self.assertIn(f"is `{expected}`", readme)
                    print(f"OK  {command}")


if __name__ == "__main__":
    unittest.main()
