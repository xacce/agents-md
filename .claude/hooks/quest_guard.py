#!/usr/bin/env python3
"""PreToolUse guard: the `quest` label is set only by `.claude/tools/quest` (skill `quests`); `need-accepted` only by `quest accept` on the user's word in chat.

Refuses Bash commands that add, remove or edit the `quest` label through gh; exit 2 = blocked.
"""
import json
import re
import sys
from pathlib import Path

LABEL_FLAG = re.compile(r"(?:--(?:add-|remove-)?label|-l)[\s=]+['\"]?(?:[^'\"\s]*,)?(?:quest|need-accepted)(?:[,'\"\s]|$)")
GH_ISSUE = re.compile(r"\bgh\s+(?:issue|pr)\s+(?:create|edit)\b")
GH_API_LABELS = re.compile(r"\bgh\s+api\b[^\n]*\blabels\b[^\n]*\b(?:quest|need-accepted)\b|\bgh\s+api\b[^\n]*\b(?:quest|need-accepted)\b[^\n]*\blabels\b")
ROOT = Path(__file__).resolve().parents[2]
try:
    TOOL = "~/" + str((ROOT / ".claude" / "tools" / "quest").relative_to(Path.home()))
except ValueError:
    TOOL = str(ROOT / ".claude" / "tools" / "quest")
GH_LABEL = re.compile(r"\bgh\s+label\s+(?:edit|delete)\s+['\"]?(?:quest|need-accepted)\b")


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    if event.get("tool_name") != "Bash":
        return 0
    cmd = (event.get("tool_input") or {}).get("command", "")
    if (GH_ISSUE.search(cmd) and LABEL_FLAG.search(cmd)) or GH_API_LABELS.search(cmd) or GH_LABEL.search(cmd):
        print(f"quests are created only by skill `quests` via `{TOOL} create`; "
              f"the `quest` label is never set, removed or edited by hand; `need-accepted` only via `{TOOL} accept --epic N` on the user's acceptance in chat", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
