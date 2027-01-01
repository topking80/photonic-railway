"""Rebuild the R3 visual CAD package using Python 3.12 and CadQuery 2.7.0."""
import argparse
import csv
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--render", action="store_true", help="Render CAD and export GLBs with Blender 4.3")
args = parser.parse_args()
for script in ("orbital_R2/source/build_shells.py", "source/build_complete.py", "source/validate_complete.py"):
    subprocess.run([sys.executable, str(root / script)], cwd=root, check=True)
with (root / "documentation/Validation.csv").open(newline="") as f:
    checks = list(csv.DictReader(f))
if len(checks) != 335 or any(item["file_check_pass"] != "True" for item in checks):
    raise SystemExit("R3 file validation failed or count changed; inspect Validation.csv.")
if args.render:
    for script in ("orbital_R2/source/render_shells.py", "source/render_complete.py"):
        subprocess.run(["blender", "-b", "-P", str(root / script)], cwd=root, check=True)
print("Rebuilt R3 visual geometry. File integrity only; not engineering validation.")
