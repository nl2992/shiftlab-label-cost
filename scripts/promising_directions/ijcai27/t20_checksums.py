"""T20: verify sha256 of the committed loss caches against configs/promising_directions/real_datasets.json,
and write/verify a manifest of the IJCAI27 result files (docs/promising_directions/ijcai27/*.json*, *.md)."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LOSSES = ROOT / "docs/promising_directions/results/b3_plus/all_streams/losses"
MANIFEST = ROOT / "docs/promising_directions/ijcai27/CHECKSUMS.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(write):
    cfg = json.load(open(ROOT / "configs/promising_directions/real_datasets.json"))["datasets"]
    bad, n = [], 0
    for name, e in cfg.items():
        p = LOSSES / f"{name}.npz"
        if not p.exists():
            bad.append(f"missing loss cache {name}")
        elif sha(p) != e["sha256"]:
            bad.append(f"loss cache differs {name}")
        else:
            n += 1
    files = sorted(p for p in (ROOT / "docs/promising_directions/ijcai27").iterdir() if p.is_file() and p.name != "CHECKSUMS.json")
    cur = {p.name: sha(p) for p in files}
    if write:
        MANIFEST.write_text(json.dumps(cur, indent=1, sort_keys=True))
    else:
        ref = json.load(open(MANIFEST))
        bad += [f"result file differs {k}" for k in ref if cur.get(k) != ref[k]]
    print(f"loss caches verified: {n}/{len(cfg)}; result files hashed: {len(cur)}")
    print("\n".join(bad) if bad else "ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main("--write" in sys.argv))
