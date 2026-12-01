"""Package the complete standalone integration project."""
from pathlib import Path
from setuptools import setup
ROOT = Path(__file__).parent
assets = [ROOT / name for name in ("extension.json", "README.md", "pyproject.toml", "setup.py", "MANIFEST.in")]
for directory in ("configs", "examples", "docker", "locks", "runtime", "src"):
    assets.extend(path for path in (ROOT / directory).rglob("*") if path.is_file()
                  and not any(part == "__pycache__" or part.endswith(".egg-info") for part in path.parts)
                  and path.suffix not in {".pyc", ".pyo"})
groups = {}
for path in sorted(assets):
    target = Path("share/ovlab/plugins/libero") / path.relative_to(ROOT).parent
    groups.setdefault(target.as_posix(), []).append(path.relative_to(ROOT).as_posix())
setup(data_files=list(groups.items()))
