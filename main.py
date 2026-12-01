"""One-line language roast: gate check and staging."""

import json
import os
from pathlib import Path

CAP = 160
ROOT = Path(__file__).resolve().parent


def main():
    roast = (ROOT / "entry.txt").read_text(encoding="utf-8").strip()
    rules = [
        ("nonempty", lambda t: len(t) > 0),
        ("within_cap", lambda t: len(t) <= CAP),
        ("single_line", lambda t: "\n" not in t),
    ]
    failed = [name for name, rule in rules if not rule(roast)]
    report = {"entry": "entry.txt", "about": "programming language roast",
              "n": len(roast), "cap": CAP, "failed": failed}
    if failed:
        print(json.dumps(report))
        raise SystemExit(1)
    yard = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    yard.mkdir(parents=True, exist_ok=True)
    (yard / "entry.txt").write_text(roast + "\n", encoding="utf-8", newline="\n")
    report["copied"] = str(yard / "entry.txt")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
