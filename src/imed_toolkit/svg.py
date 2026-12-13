import re
import xml.etree.ElementTree as ET

def validate_svg(source):
    """Conservative static SVG subset; not a general-purpose sanitizer."""
    if not isinstance(source, str) or len(source) > 250_000:
        return ['Expected SVG text of at most 250000 characters']
    if re.search(r'<!DOCTYPE|<!ENTITY|<\?(?!xml\s)', source, re.I):
        return ["DTD/entity declarations and processing instructions prohibited"]
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        return [str(exc)]
    errors = []
    allowed = set("svg title desc g path rect circle ellipse line polygon polyline text tspan".split())
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        errors.append("Expected SVG root")
    attributes = set('id viewBox width height x y x1 y1 x2 y2 cx cy r rx ry d points fill stroke stroke-width stroke-linecap stroke-linejoin opacity fill-opacity stroke-opacity transform font-size font-family font-weight text-anchor dominant-baseline dx dy role aria-label aria-labelledby aria-describedby preserveAspectRatio'.split())
    if sum(1 for _ in root.iter()) > 5000:
        return ['Too many SVG elements']
    for node in root.iter():
        if node.tag not in {"{http://www.w3.org/2000/svg}"+tag for tag in allowed}:
            errors.append("Unsupported element: "+node.tag)
        for key, value in node.attrib.items():
            if key not in attributes or key.startswith("{") or key.lower().startswith("on") or key.lower() in {"href","src","style"} or re.search(r"url\s*\(", value, re.I):
                errors.append("Unsupported attribute: "+key)
    return errors

