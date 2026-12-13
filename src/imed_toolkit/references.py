import re

def validate_references(text, numbers):
    """Check numeric bracket citations against a supplied bibliography."""
    known = set(numbers)
    cited = {int(n) for match in re.findall(r'\[(\d+(?:\s*,\s*\d+)*)\]', text) for n in match.split(",")}
    return sorted(cited-known)

