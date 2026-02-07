from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

from .modules import ModuleDefinition
from .workflow import ModuleStep, Workflow


@dataclass
class ExecutionResult:
    """Result of running a workflow."""

    outputs: Dict[str, Any]
    log: List[Dict[str, Any]] = field(default_factory=list)


class WorkflowExecutor:
    """Execute workflow steps sequentially."""

    def __init__(self, registry: Dict[str, ModuleDefinition]) -> None:
        self._registry = registry

    def run(self, workflow: Workflow) -> ExecutionResult:
        context: Dict[str, Any] = {"log": []}
        outputs: Dict[str, Any] = {}

        for step in workflow.ordered_steps():
            outputs = self._run_step(step, outputs, context)

        return ExecutionResult(outputs=outputs, log=context.get("log", []))

    def _run_step(
        self,
        step: ModuleStep,
        previous_outputs: Dict[str, Any],
        context: Dict[str, Any],
    ) -> Dict[str, Any]:
        module = self._registry.get(step.module)
        if not module:
            raise KeyError(f"Module '{step.module}' not found for step '{step.name}'.")

        resolved_inputs = self._resolve_inputs(step, previous_outputs)
        return module.runner.run(resolved_inputs, context)

    @staticmethod
    def _resolve_inputs(step: ModuleStep, previous_outputs: Dict[str, Any]) -> Dict[str, Any]:
        resolved = dict(step.inputs)
        for key, source_key in step.outputs.items():
            resolved[key] = previous_outputs.get(source_key)
        return resolved
