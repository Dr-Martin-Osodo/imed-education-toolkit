"""Small dependency-free educational content utilities."""
import argparse
import json
import random
import re
import xml.etree.ElementTree as ET
from pathlib import Path

def validate_svg(source):
    """Conservative static SVG subset; not a general-purpose sanitizer."""
    if re.search(r'<!DOCTYPE|<!ENTITY', source, re.I):
        return ["DTD/entity declarations prohibited"]
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        return [str(exc)]
    errors = []
    allowed = set("svg title desc g path rect circle ellipse line polygon polyline text tspan".split())
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        errors.append("Expected SVG root")
    for node in root.iter():
        if node.tag not in {"{http://www.w3.org/2000/svg}"+tag for tag in allowed}:
            errors.append("Unsupported element: "+node.tag)
        for key, value in node.attrib.items():
            if key.startswith("{") or key.lower().startswith("on") or key.lower() in {"href","src","style"} or re.search(r"url\s*\(", value, re.I):
                errors.append("Unsupported attribute: "+key)
    return errors

def validate_questions(items):
    errors, seen = [], set()
    if not isinstance(items, list):
        return ["Expected a list"]
    for i, q in enumerate(items):
        if not isinstance(q, dict):
            errors.append(f"Item {i}: expected object")
            continue
        ident = q.get("id")
        if not isinstance(ident, str) or not ident.strip() or ident in seen:
            errors.append(f"Item {i}: invalid or duplicate ID")
        else:
            seen.add(ident)
        options = q.get("options")
        if not isinstance(options, list) or len(options)<2 or not all(isinstance(o,str) and o.strip() for o in options):
            errors.append(f"Item {i}: invalid options")
        elif type(q.get("answer")) is not int or not 0 <= q["answer"] < len(options):
            errors.append(f"Item {i}: invalid answer index")
        if type(q.get("tier")) is not int or not 0 <= q["tier"] <= 4:
            errors.append(f"Item {i}: invalid tier")
        if not isinstance(q.get("stem"), str) or not q["stem"].strip():
            errors.append(f"Item {i}: missing stem")
    return errors

def interleave(items, seed=None):
    """Shuffle within tiers, avoiding adjacent equal tiers when feasible."""
    rng = random.Random(seed)
    groups = {}
    for item in items:
        groups.setdefault(item["tier"], []).append(item)
    for group in groups.values():
        rng.shuffle(group)
    result, previous = [], None
    while groups:
        choices = [k for k in groups if k != previous] or list(groups)
        rng.shuffle(choices)
        tier = max(choices, key=lambda k: len(groups[k]))
        result.append(groups[tier].pop())
        if not groups[tier]:
            del groups[tier]
        previous = tier
    return result

def validate_references(text, numbers):
    """Check numeric bracket citations against a supplied bibliography."""
    known = set(numbers)
    cited = {int(n) for match in re.findall(r'\[(\d+(?:\s*,\s*\d+)*)\]', text) for n in match.split(",")}
    return sorted(cited-known)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=["svg","questions"])
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    source = args.file.read_text(encoding="utf-8")
    errors = validate_svg(source) if args.kind == "svg" else validate_questions(json.loads(source))
    print("\n".join(errors) if errors else "OK")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
