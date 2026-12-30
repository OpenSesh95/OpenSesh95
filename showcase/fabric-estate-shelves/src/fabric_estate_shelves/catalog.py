"""Discover shelves/projects from the folder convention.

Convention: shelves/<layer>/<NN-name>/README.md and projects/<slug>/README.md.
The filesystem is the catalog; there is no registry file to drift.
"""
from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path

_SHELF = re.compile(r"^(\d{2})-([a-z0-9-]+)$")

@dataclass(frozen=True)
class Shelf:
    layer: str
    number: int
    slug: str
    path: Path

    @property
    def title(self) -> str:
        return self.slug.replace("-", " ").title()

def discover_shelves(root: Path) -> list[Shelf]:
    """Return shelves under root/<layer>/<NN-name>/, sorted by layer then number."""
    found: list[Shelf] = []
    if not root.is_dir():
        return found
    for layer_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        for shelf_dir in sorted(p for p in layer_dir.iterdir() if p.is_dir()):
            m = _SHELF.match(shelf_dir.name)
            if m and (shelf_dir / "README.md").is_file():
                found.append(Shelf(layer_dir.name, int(m.group(1)), m.group(2), shelf_dir))
    return sorted(found, key=lambda s: (s.layer, s.number, s.slug))

def validate_shelves(shelves: list[Shelf]) -> list[str]:
    """Flag duplicate numbers within a layer (order must stay unambiguous)."""
    problems, seen = [], set()
    for s in shelves:
        key = (s.layer, s.number)
        if key in seen:
            problems.append(f"duplicate shelf number {s.number:02d} in layer {s.layer}")
        seen.add(key)
    return problems

def render_index(shelves: list[Shelf]) -> str:
    lines = ["# Shelf Index", ""]
    layer = None
    for s in shelves:
        if s.layer != layer:
            layer = s.layer
            lines += [f"## {layer.title()}", ""]
        lines.append(f"- {s.number:02d} {s.title} (`{s.layer}/{s.number:02d}-{s.slug}`)")
    return "\n".join(lines) + "\n"
