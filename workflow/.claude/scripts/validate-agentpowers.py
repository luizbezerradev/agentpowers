#!/usr/bin/env python3
"""Validação estrutural local; não chama Claude nem GitHub."""
from pathlib import Path
import json
import re
import sys
import yaml

root = Path(__file__).resolve().parents[2]

def metadata(path):
    parts = path.read_text(encoding="utf-8").split("---", 2)
    assert len(parts) == 3 and not parts[0].strip(), f"Frontmatter ausente: {path}"
    data = yaml.safe_load(parts[1])
    assert isinstance(data, dict) and data.get("description"), path
    return data

def main():
    skills = sorted((root / ".claude/skills").glob("*/SKILL.md"))
    assert {p.parent.name for p in skills} == {"guide-workflow", "explore", "design", "plan-change", "diagnose", "tdd", "review-change", "audit-security", "pr-review", "deliver", "documentation", "parallel-work", "grill-me", "ponytail", "user-qa"}
    for path in skills:
        data = metadata(path)
        assert data["name"] == path.parent.name, path
        assert re.fullmatch(r"[a-z0-9-]+", data["name"]), path
    agents = sorted((root / ".claude/agents").glob("*.md"))
    assert {p.stem for p in agents} == {"bulk-reader", "reviewer", "security-auditor", "frontend-specialist", "backend-specialist", "qa-specialist", "dry-run", "ci-runner"}
    readonly = {"bulk-reader", "reviewer", "security-auditor", "dry-run"}
    for path in agents:
        data = metadata(path)
        assert data["name"] == path.stem, path
        if path.stem in readonly:
            assert data["tools"] == "Read, Grep, Glob", path
            assert data["permissionMode"] == "plan", path
        elif path.stem == "ci-runner":
            assert set(data["tools"].split(", ")) == {"Bash", "Read", "Grep"}, path
        else:
            assert set(data["tools"].split(", ")) == {"Read", "Grep", "Glob", "Bash", "Write", "Edit"}, path
        assert data["model"] == ("haiku" if path.stem in {"bulk-reader", "ci-runner"} else "sonnet"), path
    assert metadata(root / ".claude/skills/grill-me/SKILL.md")["disable-model-invocation"] is True
    assert (root / ".claude/scripts/with-test-lock.sh").is_file()
    haiku = metadata(root / ".claude/agents/bulk-reader.md")
    assert haiku["model"] == "haiku" and haiku["effort"] == "low"
    commands = sorted((root / ".claude/commands").rglob("*.md"))
    assert len(commands) == 6
    for path in commands:
        data = metadata(path)
        assert data["disable-model-invocation"] is True, path
        for target in re.findall(r"`(\.claude/skills/[^\s`]+/SKILL\.md)`", path.read_text()):
            assert (root / target).is_file(), target
    config = json.loads((root / ".claude/settings.json").read_text())
    assert config["hooks"]["PreToolUse"][0]["matcher"] == "Bash"
    assert (root / ".claude/hooks/guard.sh").is_file()
    assert not (root / ".claude/skills/codeform/methodology.md").exists()
    assert not (root / ".claude/codeform-CLAUDE.md").exists()
    print(f"OK: {len(skills)} skills, {len(agents)} agentes e {len(commands)} comandos; frontmatter e configuração consistentes.")

if __name__ == "__main__":
    try:
        main()
    except (AssertionError, KeyError, ValueError) as error:
        print(f"FALHA: {error}", file=sys.stderr)
        sys.exit(1)
