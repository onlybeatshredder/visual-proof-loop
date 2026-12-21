# Visual Proof Loop

Screenshot-loop visual workflow for AI-built games and design. Default rule: code passing tests proves delivery, not looks or sound. Render, screenshot, inspect, fix, repeat until no failure condition appears. Born from shipping games checked by code instead of by looking, and from the Three.js WebGPU demo recipe: PBR, volumetric fog, AO, dynamic shadows, environment reflections, ACES tone mapping, real water shaders, and an AI that screenshots itself and iterates.

## What's inside

- `SKILL.md` — one fused agent skill: the loop, hard rules, platform pointers. Drop it in your agent skills folder.
- `references/threejs-webgpu.md` — Three.js WebGPURenderer + TSL recipe, Tweakpane, Playwright capture loop.
- `references/godot-summer.md` — Godot / Summer Engine equivalents table.
- `references/run-world.md` — paste-ready RUN.world AAA graphics prompt.
- `references/failure-checklist.md` — if any item appears in a screenshot, it is not done.
- `references/ui-design.md` — UI arsenal pointers, WCAG AA, reduced-motion rules.
- `references/audio-proof.md` — measured audio proof, Godot web Master-bus rule, no-cache deploys.
- `mcp-server/server.py` — zero-dependency stdio MCP server.

## MCP server

Tools: `get_workflow`, `get_graphics_prompt` (platform: threejs|godot|run), `get_failure_checklist`, `screenshot_loop_plan`.

```json
{
  "mcpServers": {
    "visual-proof-loop": {
      "command": "python3",
      "args": ["/path/to/visual-proof-loop/mcp-server/server.py"]
    }
  }
}
```

Test it:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python3 mcp-server/server.py
```

## The loop in 30 seconds

1. Build the smallest renderable slice.
2. Screenshot 4 fixed angles + mobile portrait (+ reduced-motion pass for UI).
3. Inspect against the failure checklist. Fix the worst issue.
4. Re-screenshot the same angles. Minimum 3 rounds.
5. Audio gets a measured peak, not an assumption.
6. Ship with final screenshots and a per-round fix list.

By Beatshredder Digital. MIT license.
