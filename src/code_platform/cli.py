from __future__ import annotations

import argparse
import json
from pathlib import Path

from .executor import WorkflowExecutor
from .modules import default_registry
from .storage import load_workflow


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run Code-platform workflows.")
    parser.add_argument("--workflow", type=Path, required=True, help="Path to workflow JSON")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    workflow = load_workflow(args.workflow)
    executor = WorkflowExecutor(default_registry())
    result = executor.run(workflow)

    print(json.dumps({"outputs": result.outputs, "log": result.log}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
