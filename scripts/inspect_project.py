#!/usr/bin/env python3
"""Read-only project inspector for CodexFlow."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path
from typing import Any, NamedTuple


MEMORY_FILES = [
    "AGENTS.md",
    "MEMORY_INDEX.md",
    "NEXT_TASKS.md",
    "PROJECT_CONTEXT.md",
    "PROGRESS.md",
    "DECISIONS.md",
    "VERIFICATION.md",
]


class CmdResult(NamedTuple):
    code: int
    output: str


def run_result(cmd: list[str], cwd: Path) -> CmdResult:
    try:
        result = subprocess.run(
            cmd,
            cwd=str(cwd),
            text=True,
            capture_output=True,
            timeout=5,
            check=False,
        )
    except Exception as exc:  # noqa: BLE001 - diagnostics only
        return CmdResult(1, f"unavailable: {exc}")
    output = (result.stdout or result.stderr).strip()
    return CmdResult(result.returncode, output if output else "")


def run(cmd: list[str], cwd: Path) -> str:
    return run_result(cmd, cwd).output


def load_package_scripts(path: Path) -> dict[str, str]:
    package_json = path / "package.json"
    if not package_json.exists():
        return {}
    try:
        data = json.loads(package_json.read_text(encoding="utf-8"))
    except Exception:
        return {}
    scripts = data.get("scripts", {})
    return scripts if isinstance(scripts, dict) else {}


def detect_stack(root: Path) -> list[str]:
    stack: list[str] = []
    names = {p.name.lower() for p in root.iterdir()}
    if "package.json" in names:
        stack.append("Node.js")
    if any(name.startswith("vite.config") for name in names):
        stack.append("Vite")
    if "next.config.js" in names or "next.config.mjs" in names:
        stack.append("Next.js")
    if "requirements.txt" in names or "pyproject.toml" in names:
        stack.append("Python")
    if "main.py" in names or any(root.glob("**/main.py")):
        stack.append("FastAPI/Python candidate")
    if "pom.xml" in names:
        stack.append("Java/Maven")
    if "docker-compose.yml" in names or "docker-compose.yaml" in names:
        stack.append("Docker Compose")
    if any(root.glob("**/*.wxml")):
        stack.append("WeChat mini program candidate")
    return stack


def detect_commands(root: Path) -> dict[str, Any]:
    commands: dict[str, Any] = {}
    scripts = load_package_scripts(root)
    if scripts:
        commands["package_scripts"] = scripts
    if (root / "requirements.txt").exists():
        commands["python_install"] = "python -m pip install -r requirements.txt"
    if (root / "pyproject.toml").exists():
        commands["python_project"] = "pyproject.toml present"
    if (root / "docker-compose.yml").exists() or (root / "docker-compose.yaml").exists():
        commands["docker"] = "docker compose up"
    return commands


def find_project_markers(root: Path) -> list[str]:
    markers = [
        "package.json",
        "vite.config.js",
        "vite.config.ts",
        "requirements.txt",
        "pyproject.toml",
        "main.py",
        "manage.py",
        "docker-compose.yml",
        "docker-compose.yaml",
        ".git",
    ]
    return [marker for marker in markers if (root / marker).exists()]


def inspect(root: Path) -> dict[str, Any]:
    root = root.resolve()
    memory = {name: (root / name).exists() for name in MEMORY_FILES}
    git_check = run_result(["git", "rev-parse", "--is-inside-work-tree"], root)
    git_present = git_check.code == 0 and git_check.output.lower() == "true"
    info: dict[str, Any] = {
        "root": str(root),
        "markers": find_project_markers(root),
        "memory_files": memory,
        "stack": detect_stack(root),
        "commands": detect_commands(root),
        "git": {
            "present": git_present,
            "top_level": run(["git", "rev-parse", "--show-toplevel"], root) if git_present else "",
            "branch": run(["git", "branch", "--show-current"], root) if git_present else "",
            "remote": run(["git", "remote", "-v"], root) if git_present else "",
            "status_short": run(["git", "status", "--short"], root) if git_present else "",
        },
    }
    return info


def print_markdown(info: dict[str, Any]) -> None:
    print(f"# Project Inspection\n")
    print(f"- Root: `{info['root']}`")
    print(f"- Markers: {', '.join(info['markers']) or 'none'}")
    print(f"- Stack: {', '.join(info['stack']) or 'unknown'}")
    print("\n## Memory Files")
    for name, exists in info["memory_files"].items():
        print(f"- {name}: {'present' if exists else 'missing'}")
    print("\n## Commands")
    commands = info["commands"]
    if not commands:
        print("- none detected")
    else:
        for key, value in commands.items():
            if isinstance(value, dict):
                print(f"- {key}:")
                for script_name, script_cmd in value.items():
                    print(f"  - {script_name}: `{script_cmd}`")
            else:
                print(f"- {key}: `{value}`")
    print("\n## Git")
    git = info["git"]
    print(f"- Present: {git['present']}")
    if git["top_level"]:
        print(f"- Top level: `{git['top_level']}`")
    if git["branch"]:
        print(f"- Branch: `{git['branch']}`")
    if git["remote"]:
        print("- Remote:")
        print("```text")
        print(git["remote"])
        print("```")
    if git["status_short"]:
        print("- Status:")
        print("```text")
        print(git["status_short"])
        print("```")


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a project without writing files.")
    parser.add_argument("--root", default=os.getcwd(), help="Project root to inspect.")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown.")
    args = parser.parse_args()

    info = inspect(Path(args.root))
    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        print_markdown(info)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
