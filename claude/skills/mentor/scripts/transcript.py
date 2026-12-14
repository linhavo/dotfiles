"""Print a Claude Code session transcript as readable text: user and assistant messages, tool calls as one-line stubs."""
import json, pathlib, sys

if len(sys.argv) != 2:
    sys.exit("usage: transcript.py <session-id>")
sid = sys.argv[1]
matches = list(pathlib.Path.home().glob(f".claude/projects/*/{sid}.jsonl"))
if not matches:
    sys.exit(f"session {sid} not found under ~/.claude/projects")

for line in matches[0].open():
    try:
        d = json.loads(line)
    except ValueError:
        continue
    role = d.get("type")
    if role not in ("user", "assistant"):
        continue
    content = d.get("message", {}).get("content")
    if isinstance(content, str):
        print(f"\n### {role.upper()}:\n{content}")
        continue
    for block in content or []:
        kind = block.get("type")
        if kind == "text":
            print(f"\n### {role.upper()}:\n{block['text']}")
        elif kind == "tool_use":
            print(f"[tool {block['name']}: {json.dumps(block['input'], ensure_ascii=False)[:200]}]")
