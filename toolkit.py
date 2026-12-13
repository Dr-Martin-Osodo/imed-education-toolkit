"""Compatibility entry point; install with pip install -e . first."""
from imed_toolkit import *
from imed_toolkit.cli import main
if __name__ == "__main__":
    raise SystemExit(main())
