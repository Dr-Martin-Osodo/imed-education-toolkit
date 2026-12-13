def validate_questions(items):
    errors, seen = [], set()
    if not isinstance(items, list):
        return ["Expected a list"]
    if not items:
        return ['Expected at least one question']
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
        if isinstance(options, list) and all(isinstance(o, str) for o in options) and len({o.strip().casefold() for o in options}) != len(options):
            errors.append(f'Item {i}: duplicate options')
        if 'rationales' in q and (not isinstance(q['rationales'], list) or not isinstance(options, list) or len(q['rationales']) != len(options) or not all(isinstance(r, str) and r.strip() for r in q['rationales'])):
            errors.append(f'Item {i}: invalid rationales')
        if type(q.get("tier")) is not int or not 0 <= q["tier"] <= 4:
            errors.append(f"Item {i}: invalid tier")
        if not isinstance(q.get("stem"), str) or not q["stem"].strip():
            errors.append(f"Item {i}: missing stem")
    return errors

