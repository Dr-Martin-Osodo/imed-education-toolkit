import random

def interleave(items, seed=None):
    """Shuffle within tiers, avoiding adjacent equal tiers when feasible."""
    items = list(items)
    if any(not isinstance(x, dict) or type(x.get('tier')) is not int or not 0 <= x['tier'] <= 4 for x in items):
        raise ValueError('Expected items with integer tiers 0–4')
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

