"""Link the shared skill sources into a project's native discovery folders.

Python 3.9+; preview by default. No downloads, policy changes, or overwrites.
"""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


SKILLS = (
    "software-lifecycle", "software-requirement", "software-specification",
    "software-architecture", "software-detail-design", "software-coding",
    "software-unit-test", "software-integration-test", "software-system-test",
    "software-uat", "software-handover",
)

HOST_FOLDERS = {
    "codex": (".agents",), "claude": (".claude",),
    "opencode": (".opencode",), "gemini": (".gemini",),
    "both": (".agents", ".claude"),
    "all": (".agents", ".claude", ".opencode", ".gemini"),
}


def is_link(path):
    if path.is_symlink():
        return True
    # Windows junctions are reparse points but are not always is_symlink().
    if os.name == "nt" and os.path.lexists(path):
        import stat
        return bool(path.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    return False


def plan_install(source_root, project_root, host):
    if host not in HOST_FOLDERS:
        raise ValueError(f"Unsupported native skill host: {host}")
    folders = HOST_FOLDERS[host]
    plan = []
    for folder in folders:
        host_root = project_root / folder
        skills_root = host_root / "skills"
        for parent in (host_root, skills_root):
            if os.path.lexists(parent) and (is_link(parent) or not parent.is_dir()):
                raise ValueError(f"Destination parent must be a regular directory: {parent}")
        for name in SKILLS:
            source = source_root / name
            if not (source / "SKILL.md").is_file():
                raise ValueError(f"Missing source skill: {source}")
            destination = skills_root / name
            action = "create_link"
            if os.path.lexists(destination):
                if not is_link(destination) or destination.resolve() != source.resolve():
                    raise ValueError(f"Destination conflict; nothing overwritten: {destination}")
                action = "already_linked"
            plan.append({"action": action, "source": str(source), "destination": str(destination)})
    return plan


def create_link(source, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        # Ordinary filesystem command, with paths passed as environment values.
        # No .ps1 execution, shell text interpolation, or execution-policy override.
        child_env = os.environ.copy()
        child_env["LIFECYCLE_SKILL_SOURCE"] = str(source)
        child_env["LIFECYCLE_SKILL_DESTINATION"] = str(destination)
        command = (
            "$ErrorActionPreference = 'Stop'; "
            "New-Item -ItemType Junction -Path $env:LIFECYCLE_SKILL_DESTINATION "
            "-Target $env:LIFECYCLE_SKILL_SOURCE | Out-Null"
        )
        result = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", command],
            env=child_env, capture_output=True, text=True,
        )
        if result.returncode:
            raise OSError(result.stderr.strip() or "Could not create junction")
    else:
        destination.symlink_to(source, target_is_directory=True)
    if destination.resolve() != source.resolve():
        raise OSError(f"Link verification failed: {destination}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--host", choices=tuple(HOST_FOLDERS), default="both",
                        help="both preserves Codex+Claude; all adds OpenCode+Gemini CLI. Aider/Ollama use the context adapter.")
    parser.add_argument("--apply", action="store_true", help="Create links; without this flag only preview.")
    args = parser.parse_args()
    source_root = Path(__file__).resolve().parent.parent
    project_root = args.project.resolve(strict=True)
    if not project_root.is_dir():
        raise ValueError("--project must name an existing directory")
    plan = plan_install(source_root, project_root, args.host)
    if args.apply:
        for entry in plan:
            if entry["action"] == "create_link":
                create_link(Path(entry["source"]), Path(entry["destination"]))
    print(json.dumps({"applied": args.apply, "plan": plan}, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
