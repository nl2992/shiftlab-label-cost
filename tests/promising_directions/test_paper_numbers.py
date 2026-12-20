import subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]

def run(script):
    return subprocess.run([sys.executable, str(R / "scripts/promising_directions" / script)], capture_output=True, text=True)

def test_published_table_matches_raw_results():
    r = run("f6c_published_table_check.py")
    assert "mismatches: 0" in r.stdout, r.stdout + r.stderr

def test_reversal_numbers_script_runs():
    r = run("f6c_reversal_numbers_check.py")
    assert r.returncode == 0 and "pooled_P7s_minus_P3b" in r.stdout
