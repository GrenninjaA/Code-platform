from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass(frozen=True)
class ModuleStep:
    """Single module step in a workflow."""

    name: str
    module: str
    inputs: Dict[str, Any] = field(default_factory=dict)
    outputs: Dict[str, str] = field(default_factory=dict)
    next_steps: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class Workflow:
    """Workflow definition containing multiple steps."""

    name: str
    steps: Dict[str, ModuleStep]

    def ordered_steps(self) -> List[ModuleStep]:
        """Return steps in a stable order based on insertion in the workflow."""

        return list(self.steps.values())
