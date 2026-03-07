"""Environment diagnostics for local setup issues."""

from __future__ import annotations

import importlib.util
import sys

REQUIRED = ["dash", "plotly", "pandas", "numpy", "yfinance", "gunicorn"]


def main() -> int:
    print("Python:", sys.version.split()[0])
    missing = []
    for module in REQUIRED:
        found = importlib.util.find_spec(module) is not None
        status = "OK" if found else "MISSING"
        print(f" - {module:<10} {status}")
        if not found:
            missing.append(module)

    if missing:
        print("\nMissing packages detected.")
        print("Install with: pip install -r requirements.txt")
        print("If behind a proxy, set PIP_INDEX_URL / PIP_EXTRA_INDEX_URL accordingly.")
        return 1

    print("\nAll required packages are available.")
    print("Start app with: python app.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
