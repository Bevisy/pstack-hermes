"""Run with Hermes Agent on sys.path. No profile, credentials or model calls required."""
import json
import os
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def check():
    from hermes_constants import get_hermes_home
    assert Path(get_hermes_home()).resolve() == Path(os.environ["HERMES_HOME"]).resolve()
    from agent.skill_commands import build_skill_invocation_message, get_plugin_skill_commands
    from tools.skills_tool import skill_view

    commands = get_plugin_skill_commands()
    expected = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    registered = {k.split(":", 1)[1] for k in commands if k.startswith("/pstack:")}
    assert registered == expected and len(expected) == 60, (expected - registered, registered - expected)
    for name in sorted(expected):
        result = json.loads(skill_view(f"pstack:{name}"))
        assert result["success"] and result["content"], (name, result.get("error"))
    message = build_skill_invocation_message("/pstack:poteto-mode", "Investigate sample-42")
    assert message and "sample-42" in message and "delegate_task" in message
    mode = ROOT / "skills/poteto-mode"
    playbooks = list(mode.glob("playbooks/*.md"))
    assert len(playbooks) == 22
    for path in playbooks:
        assert f"`{path.stem}`" in message, path
    roles = [mode / "references" / f"{name}.md" for name in ("hermes", "poteto-agent", "comment-sicko")]
    for path in [*playbooks, mode / "worker.md", *roles]:
        rel = str(path.relative_to(mode))
        result = json.loads(skill_view("pstack:poteto-mode", file_path=rel))
        assert result["success"] and result["content"].strip() == path.read_text().strip(), rel
    print(f"PASS {len(registered)} skills, {len(playbooks)} playbooks, worker instructions and slash dispatch")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp)
        os.environ["HERMES_HOME"] = tmp
        (home / "config.yaml").write_text("plugins:\n  enabled: [pstack]\n")
        shutil.copytree(ROOT, home / "plugins/pstack", ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"))
        check()
