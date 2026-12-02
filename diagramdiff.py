"""diagramdiff — a structural diff of two sketches."""
from __future__ import annotations


def diff(before: list[dict], after: list[dict]) -> dict:
    def index(nodes: list[dict]) -> dict[str, str]:
        found = {}
        for node in nodes:
            ident = str(node.get("id", "")).strip()
            label = str(node.get("label", "")).strip()
            if not ident or not label:
                raise ValueError("id and label required")
            if ident in found:
                raise ValueError("duplicate id")
            found[ident] = label
        return found

    left, right = index(before), index(after)
    return {
        "added": sorted(set(right) - set(left)),
        "removed": sorted(set(left) - set(right)),
        "relabeled": sorted(ident for ident in set(left) & set(right) if left[ident] != right[ident]),
    }
