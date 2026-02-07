from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Protocol


class ModuleRunner(Protocol):
    """Protocol for executable modules."""

    def run(self, inputs: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        ...


@dataclass(frozen=True)
class ModuleDefinition:
    """Definition of a module used in workflows."""

    name: str
    description: str
    runner: ModuleRunner


class EchoModule:
    """Simple module that echoes inputs for demo purposes."""

    def run(self, inputs: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        message = inputs.get("message", "")
        context.setdefault("log", []).append({"echo": message})
        return {"echo": message}


class DataTransformModule:
    """Module that applies a basic transform to a list of numbers."""

    def run(self, inputs: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        values = inputs.get("values", [])
        multiplier = inputs.get("multiplier", 1)
        transformed = [value * multiplier for value in values]
        context.setdefault("log", []).append({"transform": transformed})
        return {"values": transformed}


def default_registry() -> Dict[str, ModuleDefinition]:
    """Return a default registry of available modules."""

    return {
        "echo": ModuleDefinition(
            name="echo",
            description="Return the incoming message.",
            runner=EchoModule(),
        ),
        "transform": ModuleDefinition(
            name="transform",
            description="Multiply numeric list values.",
            runner=DataTransformModule(),
        ),
    }
