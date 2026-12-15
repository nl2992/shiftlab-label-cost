"""F2: clean-commit rerun of the authoritative 20-stream experiment with a repo-relative run manifest.

Refuses to run on a dirty tree. Re-runs every stream with b3_plus_all_streams.run_stream (not overwriting results.json),
compares with the committed results.json episode by episode, and writes the manifest (commit, per-file hashes with
relative paths, seed block, packages, outcome).
Usage: python scripts/promising_directions/f2_clean_rerun.py --out docs/promising_directions/RUN_MANIFEST_F2.json [--workers 7]
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import platform
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import b3_plus_all_streams as m  # noqa: E402

ROOT = m.ROOT
POLICY_FILES = ("scripts/promising_directions/b3_plus_policy.py", "scripts/promising_directions/b3_plus_baselines.py",
                "scripts/promising_directions/b3_plus_experiments.py", "scripts/promising_directions/b1_certified_switching.py",
                "scripts/promising_directions/b3_real_data.py", "scripts/promising_directions/b3_plus_all_streams.py",
                "scripts/promising_directions/real_datasets.py", "configs/promising_directions/real_datasets.json")


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git(*a) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--allow-dirty", action="store_true")
    a = ap.parse_args(argv)
    dirty = bool(git("status", "--porcelain"))
    if dirty and not a.allow_dirty:
        sys.exit("working tree is dirty; commit first (F2 requires a clean commit)")
    import numpy, pandas, scipy, sklearn
    started = datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")
    m.validate_losses()
    ref = json.loads((m.OUT / "results.json").read_text())
    with Pool(a.workers) as pool:
        new = dict(pool.map(m.run_stream, sorted(m.DATASETS.items()), chunksize=1))
    new = json.loads(json.dumps(new))
    identical = {k: new[k] == ref[k] for k in ref}
    manifest = {
        "purpose": "F2 clean-commit rerun of the authoritative 20-stream experiment",
        "git_head": git("rev-parse", "HEAD"), "git_dirty": dirty, "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "command": f"python scripts/promising_directions/f2_clean_rerun.py --out {a.out} --workers {a.workers}",
        "streams": len(new), "episodes": sum(r["K"] for r in new.values()),
        "config": {"T": 2000, "budget": m.BUDGET, "cs": m.CS, "cq": m.CQ, "n_seeds": m.N_SEEDS, "variants": list(m.VARIANTS)},
        "seed_base": 20261101, "seed_rule": "episode_u(episode_index, n_seeds, T) from b3_plus_experiments",
        "loss_files_sha256": {str(p.relative_to(ROOT)): sha(p) for p in sorted(m.LOSSES.glob("*.npz"))},
        "code_files_sha256": {p: sha(ROOT / p) for p in POLICY_FILES},
        "results_json_sha256": sha(m.OUT / "results.json"),
        "b1_record": {k: (v if k != "path" else "scripts/promising_directions/b1_certified_switching.py") for k, v in m.b1.__dict__.get("B1_RECORD", {}).items()} if hasattr(m.b1, "B1_RECORD") else None,
        "python": sys.version.split()[0], "platform": platform.platform(),
        "packages": {"numpy": numpy.__version__, "scipy": scipy.__version__, "pandas": pandas.__version__, "scikit-learn": sklearn.__version__},
        "started_utc": started, "finished_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
        "all_identical_to_committed_results": all(identical.values()), "per_stream_identical": identical,
    }
    a.out.write_text(json.dumps(manifest, indent=1) + "\n")
    print("identical streams:", sum(identical.values()), "of", len(identical), "->", a.out)
    if not all(identical.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
