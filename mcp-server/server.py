#!/usr/bin/env python3
"""Visual Proof Loop MCP server (stdio, zero dependencies).
Tools: get_workflow, get_graphics_prompt, get_failure_checklist, screenshot_loop_plan.
"""
import json, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read(rel):
    try:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        return f"(missing {rel}: {e})"

TOOLS = [
    {"name": "get_workflow", "description": "Full Visual Proof Loop workflow (SKILL.md): screenshot loop default for any game/design project.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "get_graphics_prompt", "description": "Graphics recipe/prompt for a platform: threejs, godot, or run (RUN.world paste-ready).",
     "inputSchema": {"type": "object", "properties": {"platform": {"type": "string", "enum": ["threejs", "godot", "run"]}}, "required": ["platform"]}},
    {"name": "get_failure_checklist", "description": "Failure conditions checklist: if any appear in a screenshot, it is not done.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "screenshot_loop_plan", "description": "Concrete screenshot-loop plan for a project: angles, rounds, gates.",
     "inputSchema": {"type": "object", "properties": {"project": {"type": "string"}, "platform": {"type": "string"}}, "required": ["project"]}},
]

def call(name, args):
    if name == "get_workflow":
        return read("SKILL.md")
    if name == "get_failure_checklist":
        return read("references/failure-checklist.md")
    if name == "get_graphics_prompt":
        p = (args or {}).get("platform", "threejs")
        return read({"threejs": "references/threejs-webgpu.md", "godot": "references/godot-summer.md", "run": "references/run-world.md"}.get(p, "references/threejs-webgpu.md"))
    if name == "screenshot_loop_plan":
        proj = (args or {}).get("project", "project"); plat = (args or {}).get("platform", "web")
        return (f"Screenshot loop plan for {proj} ({plat}):\n"
                "1. Build smallest renderable slice.\n"
                "2. Screenshot 4 fixed angles: spawn/first view, gameplay close-up, wide establishing, low hero. Plus mobile portrait. Plus reduced-motion pass (UI/web).\n"
                "3. Inspect each against failure checklist. Fix worst issue only.\n"
                "4. Re-screenshot SAME angles. Repeat >=3 rounds until no failure condition appears.\n"
                "5. Audio: measured analyser peak after unlock tap (Master bus on Godot web).\n"
                "6. Ship with final screenshots + per-round fix list. User phone judges quality.")
    return f"Unknown tool: {name}"

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        mid = msg.get("id"); method = msg.get("method", "")
        if method == "initialize":
            result = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                      "serverInfo": {"name": "visual-proof-loop", "version": "1.0.0"}}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            params = msg.get("params", {})
            text = call(params.get("name", ""), params.get("arguments", {}))
            result = {"content": [{"type": "text", "text": text}], "isError": False}
        elif method == "ping":
            result = {}
        else:
            if mid is None:
                continue
            print(json.dumps({"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}}), flush=True)
            continue
        if mid is not None:
            print(json.dumps({"jsonrpc": "2.0", "id": mid, "result": result}), flush=True)

if __name__ == "__main__":
    main()
