from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from .workflow import ModuleStep, Workflow


def load_workflow(path: Path) -> Workflow:
    """Load a workflow from a JSON file."""

    payload = json.loads(path.read_text(encoding="utf-8"))
    steps = {
        name: ModuleStep(
            name=name,
            module=definition["module"],
            inputs=definition.get("inputs", {}),
            outputs=definition.get("outputs", {}),
            next_steps=definition.get("next_steps", []),
        )
        for name, definition in payload.get("steps", {}).items()
    }
    return Workflow(name=payload.get("name", "workflow"), steps=steps)


def save_workflow(path: Path, workflow: Workflow) -> None:
    """Persist a workflow to a JSON file."""

    data: Dict[str, Any] = {
        "name": workflow.name,
        "steps": {
            step.name: {
                "module": step.module,
                "inputs": step.inputs,
                "outputs": step.outputs,
                "next_steps": step.next_steps,
            }
            for step in workflow.steps.values()
        },
    }
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
