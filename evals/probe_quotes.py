"""Score a local verify_quotes.py on the public diagnostic set, not an agent."""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parent / "skills/flow-rsi/scripts/verify_quotes.py"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--script", type=Path, default=DEFAULT)
    args = parser.parse_args()
    rows = (HERE / "quotes.jsonl").read_text(encoding="utf-8").splitlines()
    correct = 0
    with tempfile.TemporaryDirectory() as root:
        for line in rows:
            case = json.loads(line)
            for name in ("source", "draft"):
                (Path(root) / name).write_text(case[name], encoding="utf-8")
            run = subprocess.run(
                [sys.executable, args.script.resolve(), "--target", "draft",
                 "--corpus", "source", "--json"],
                cwd=root, text=True, capture_output=True, timeout=10)
            if run.returncode not in (0, 1) or run.stderr:
                raise RuntimeError(f"{case['id']}: {run.stderr or run.returncode}")
            report = json.loads(run.stdout)
            if (report["quotes"] != 1 or report["sources"] != 1
                    or len(report["misses"]) != run.returncode):
                raise ValueError(f"{case['id']}: invalid measurement: {report}")
            accepted = not report["misses"]
            correct += accepted == case["accept"]
            if accepted != case["accept"]:
                print(case["id"], case["family"], "false accept" if accepted else "false reject")
    print(f"{correct}/{len(rows)}")
    return int(correct != len(rows))


if __name__ == "__main__":
    sys.exit(main())
