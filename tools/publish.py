"""Commit the current PIXORA code to both GitHub repos with the same message.

usage: python tools/publish.py "feat(web): describe the change"  [--no-push]

Mirrors the working tree into D:/Aditya_Abhiram/PIXORA_publish/{Pixora,VYRA}
(Pixora -> adityaazista111 with the company email, VYRA -> adidotai with the
GitHub noreply email; both set in each repo's local git config), commits there
and pushes. Secrets, .env, the photo library, data/ and model files are never copied.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"D:\Aditya_Abhiram\PIXORA")
SRC = ROOT / "pixora"
REPOS = [ROOT.parent / "PIXORA_publish" / name for name in ("Pixora", "VYRA")]
# Pixora (company account) is published without the licence for now: no LICENSE file, no licence lines in the README
NO_LICENSE = {"Pixora"}


def strip_license(readme: str) -> str:
    edits = [
        ('  <img src="https://img.shields.io/badge/license-AGPL--3.0-3F51B5?style=flat-square" alt="AGPL-3.0">\n', ""),
        ("(v3.4.2, AGPL-3.0)", "(v3.4.2)"),
    ]
    for old, new in edits:
        if old not in readme:
            sys.exit(f"README changed, update strip_license: {old.strip()!r} not found")
        readme = readme.replace(old, new)
    head, sep, _ = readme.partition("\n## License\n")
    if not sep:
        sys.exit("README changed, update strip_license: '## License' section not found")
    return head.rstrip("\n") + "\n"


def collect():
    """published path -> source file"""
    listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=SRC,
                            capture_output=True, check=True).stdout.decode("utf-8")
    # .github/workflows is the base platform's CI: it needs that org's actions and secrets, so it only fails here
    files = {rel: SRC / rel for rel in listed.split("\0")
             if rel and not rel.startswith(".github/workflows/") and (SRC / rel).is_file()}
    for name in ("README.md", "docker-compose.yml", "example.env", "hwaccel.ml.yml", "hwaccel.transcoding.yml"):
        files[f"deploy/{name}"] = ROOT / "pixora-app" / name
    files["deploy/build/build.ps1"] = ROOT / "pixora-app/build/build.ps1"
    for name in ("idea.md", "PIXORA_BASE_PLAN.md", "PIXORA_PLAN.md", "PIXORA_DEVLOG.md"):
        files[f"project/{name}"] = ROOT / name
    for f in (ROOT / "tools").glob("*"):
        if f.is_file() and f.suffix in {".py", ".md"}:
            files[f"tools/{f.name}"] = f
    files["branding/make_logos.py"] = ROOT / "branding/make_logos.py"
    for f in (ROOT / "branding/out").glob("*"):
        files[f"branding/out/{f.name}"] = f
    for f in (ROOT / "docs/architecture").glob("*"):
        files[f"project/architecture/{f.name}"] = f
    return files


def sync(repo: Path, files: dict):
    tracked = subprocess.run(["git", "ls-files", "-z"], cwd=repo, capture_output=True, check=True).stdout.decode("utf-8")
    for rel in tracked.split("\0"):
        if rel and rel not in files:
            (repo / rel).unlink(missing_ok=True)
    for rel, src in files.items():
        dst = repo / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    message, push = sys.argv[1], "--no-push" not in sys.argv
    files = collect()
    for repo in REPOS:
        if repo.name in NO_LICENSE:
            sync(repo, {rel: src for rel, src in files.items() if rel != "LICENSE"})
            readme = repo / "README.md"
            readme.write_text(strip_license(readme.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
        else:
            sync(repo, files)
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
        if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=repo).returncode == 0:
            print(f"{repo.name}: nothing to commit")
            continue
        subprocess.run(["git", "commit", "-q", "-m", message], cwd=repo, check=True)
        print(f"{repo.name}: committed  {message}")
        if push:
            subprocess.run(["git", "push", "-q", "origin", "main"], cwd=repo, check=True)
            print(f"{repo.name}: pushed")


main()
