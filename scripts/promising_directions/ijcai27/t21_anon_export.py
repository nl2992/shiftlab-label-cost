"""T21: build an anonymous supplementary zip (no git history) and scan it for identifying strings.
Usage: python t21_anon_export.py OUT.zip   (OUT outside the repository)"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
INCLUDE = ["paper/main.tex", "paper/refs.bib", "paper/ijcai27.sty", "paper/named.bst", "paper/make_t18_assets.py", "paper/tables_t18_dp.tex", "paper/tables_t18_final.tex", "paper/tables.tex",
           "paper/figures", "paper/figs", "scripts/promising_directions/ijcai27", "tests/promising_directions/test_t20_checksums.py", "docs/promising_directions/ijcai27", "docs/promising_directions/confirmation",
           "configs/promising_directions", "docs/promising_directions/results/b3_plus/all_streams/losses", "requirements-lock.txt", "pyproject.toml"]
SKIP = ("__pycache__", ".pyc", ".DS_Store")
TEMPLATE = ("paper/ijcai27.sty", "paper/named.bst", "t21_anon_export.py")  # third-party template comments
PATH = re.compile(r"/Users/[^/\s\"]+/[^\s\"]*?(data_confirmation_raw|Research/ICML)")
BAD = re.compile(r"nigel|lucas|/Users/|hkust|@gmail|@[a-z0-9.-]+\.(edu|ac\.|com)", re.I)


def files():
    for r in INCLUDE:
        p = ROOT / r
        for f in ([p] if p.is_file() else sorted(p.rglob("*"))):
            if f.is_file() and not any(s in str(f) for s in SKIP):
                yield f


def main(out):
    hits, n = [], 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files():
            rel = f.relative_to(ROOT)
            try:
                t = PATH.sub("<DATA_ROOT>", f.read_text())
                if not any(str(rel).endswith(x) for x in TEMPLATE):
                    for i, l in enumerate(t.splitlines(), 1):
                        if BAD.search(l):
                            hits.append(f"{rel}:{i}: {l.strip()[:100]}")
                z.writestr(str(rel), t)
            except UnicodeDecodeError:
                z.write(f, rel)
            n += 1
    print(f"{n} files, {Path(out).stat().st_size / 1e6:.1f} MB; identifying-string hits: {len(hits)}")
    print("\n".join(hits[:40]))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
