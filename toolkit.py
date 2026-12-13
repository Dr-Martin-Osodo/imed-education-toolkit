"""Legacy checkout entry point, also usable without installation."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from imed_toolkit import *
from imed_toolkit.cli import main
if __name__ == "__main__":
    raise SystemExit(main())
