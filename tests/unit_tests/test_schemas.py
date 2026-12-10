"""Unit tests for langsmith.schemas."""

import ast
import inspect

from langsmith import schemas


def test_typed_dicts_only_reference_earlier_classes() -> None:
    """Pydantic <2.9 resolves TypedDict annotations eagerly, so they can't name later classes."""
    module = ast.parse(inspect.getsource(schemas))
    classes = [node for node in module.body if isinstance(node, ast.ClassDef)]
    defined_at = {node.name: node.lineno for node in classes}
    typed_dicts: set[str] = set()
    forward_refs = []
    for node in classes:
        bases = {base.id for base in node.bases if isinstance(base, ast.Name)}
        if not bases & (typed_dicts | {"TypedDict"}):
            continue
        typed_dicts.add(node.name)
        for statement in node.body:
            if not isinstance(statement, ast.AnnAssign):
                continue
            for name in ast.walk(statement.annotation):
                if isinstance(name, ast.Name) and defined_at.get(name.id, 0) > node.lineno:
                    forward_refs.append(f"{node.name} -> {name.id}")
    assert typed_dicts
    assert forward_refs == []
