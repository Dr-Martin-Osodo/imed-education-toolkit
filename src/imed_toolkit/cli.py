import argparse
import json
import sys
from pathlib import Path
from . import validate_questions, validate_svg, validate_references, interleave

def main(argv=None):
    parser = argparse.ArgumentParser(description="Educational content utilities")
    parser.add_argument("command", choices=["validate", "shuffle", "svg", "questions"])
    parser.add_argument("args", nargs="+")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--bibliography", type=Path)
    a = parser.parse_args(argv)
    try:
        if a.command == "validate" and len(a.args) == 2:
            kind, path = a.args
        elif a.command != "validate" and len(a.args) == 1:
            kind, path = a.command, a.args[0]
        else:
            parser.error("Invalid arguments")
        file = Path(path)
        if file.stat().st_size > 10_000_000:
            raise ValueError("Input exceeds 10 MB")
        source = file.read_text(encoding="utf-8")
        if kind == "svg":
            errors = validate_svg(source)
        elif kind in ("questions", "shuffle"):
            items = json.loads(source)
            errors = validate_questions(items)
            if kind == "shuffle" and not errors:
                print(json.dumps(interleave(items, a.seed), indent=2))
                return 0
        elif kind == "references" and a.bibliography:
            if a.bibliography.stat().st_size > 10_000_000:
                raise ValueError("Bibliography exceeds 10 MB")
            numbers = json.loads(a.bibliography.read_text(encoding="utf-8"))
            if not isinstance(numbers, list) or any(type(n) is not int or n < 1 for n in numbers):
                raise ValueError("Bibliography must be a JSON list of positive integers")
            errors = [f"Missing reference {n}" for n in validate_references(source, numbers)]
        else:
            parser.error("Unknown validation kind or missing --bibliography")
        print("\n".join(errors) if errors else "OK")
        return int(bool(errors))
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
