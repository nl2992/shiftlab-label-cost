import subprocess
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]


def test_loss_caches_and_ijcai27_results_match_manifest():
    r = subprocess.run([sys.executable, str(R / "scripts/promising_directions/ijcai27/t20_checksums.py")], capture_output=True, text=True)
    assert r.returncode == 0 and "loss caches verified: 20/20" in r.stdout, r.stdout + r.stderr
