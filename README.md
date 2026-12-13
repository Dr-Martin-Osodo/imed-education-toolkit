# IMED Education Toolkit

Lightweight open-source infrastructure for competency-based education, originating from practical medical education software needs. This foundation candidate provides structural assessment validation, tier-aware shuffling, restrictive SVG linting and numeric reference checking. It is not a clinical decision tool.

## Quick start

Python 3.10 or later. From a checkout:

```sh
python -m pip install .
imed validate questions examples/questions.json
imed validate svg examples/diagram.svg
imed shuffle examples/questions.json --seed 42
python -m unittest discover -s tests
```

The package has no third-party runtime dependencies. Installation requires a Python build backend. PyPI distribution is not yet available.

## Python API

```python
from imed_toolkit import validate_questions, interleave, validate_svg, validate_references
```

Validators return lists of findings; an empty list indicates no detected structural issue. Reference checking supports bracketed numeric lists, not ranges. Shuffling preserves items and avoids adjacent equal tiers where feasible. See [architecture](docs/architecture.md) for limitations.

## Scope and safety

Synthetic examples only. No licensed clinical banks or patient records. Structural validation cannot establish clinical accuracy, pedagogical difficulty, reference authenticity or SVG rendering safety. Never render untrusted SVG based solely on this lint.

MIT licensed. See CONTRIBUTING.md and SECURITY.md. Development status: unreleased foundation candidate.

Legacy checkout command: `python toolkit.py questions examples/questions.json` (no installation required). The bundled JSON Schema checks shape; runtime validation also checks answer bounds, normalized duplicates and rationale alignment.
