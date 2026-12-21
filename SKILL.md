---
name: visual-proof-loop
description: "Screenshot loop visual proof for games and design: render, screenshot, inspect, fix, repeat until AAA graphics. Use for ANY game, 3D scene, UI, website, app screen, or design project. Trigger words: graphics, AAA, make it beautiful, visual pass, polish, lighting, water shader, Three.js, WebGPU, Godot, Summer Engine, RUN.world, screenshot, looks cheap, looks flat, kid made it, verify visuals, design project, game art."
---

# Visual Proof Loop

Default workflow for every game and design project. Code passing tests proves delivery, not looks or sound. The screenshot is the gate. Prose rules are hints; measured proof is the gate.

## The loop (never skip)

1. Build the smallest playable/renderable slice first.
2. Render in a real browser/engine. Screenshot at least 4 angles: spawn/first view, gameplay close-up, wide establishing, low hero angle. Plus mobile portrait viewport. Plus a reduced-motion emulation pass for UI/web.
3. LOOK at every screenshot yourself. Judge against `references/failure-checklist.md`.
4. Fix the single worst issue. Re-render, re-screenshot the SAME angles.
5. Repeat at least 3 full rounds. Stop only when no failure condition appears.
6. Ship with final screenshots attached and a list of what each round fixed. The user's phone screenshot/listen is the final judge; never claim AAA, say what was proven.

## Hard rules

- Never call graphics or audio fixed from code, logs, file levels, or a 200 response.
- Audio: measure real output peak in a browser after simulating the unlock tap. Godot web: route to Master, never a runtime-created bus. See `references/audio-proof.md`.
- Reduced motion: honor it for decorative auto-animation only. Never gate core visuals/interaction on `prefers-reduced-motion`.
- WCAG 2.1 AA on every web/UI surface: contrast, keyboard, focus, alt text, captions.
- Defeat stale builds: no-cache headers on web game files, unique deploy artifact names, version marker verified live.
- Performance is part of polish: 60fps mid-range Android target, instancing, LOD, pooled particles, dynamic resolution before cutting lighting.

## Platform recipes

- Three.js/WebGPU/TSL: `references/threejs-webgpu.md`
- Godot / Summer Engine equivalents: `references/godot-summer.md`
- RUN.world paste-ready graphics prompt: `references/run-world.md`
- UI/design arsenal (Impeccable detector, Elaya, 21st.dev, SlopMonster): `references/ui-design.md`
- Failure conditions checklist: `references/failure-checklist.md`
- Audio proof: `references/audio-proof.md`

## MCP server

`mcp-server/server.py` (stdio, zero dependencies) exposes: `get_workflow`, `get_graphics_prompt` (platform: threejs|godot|run), `get_failure_checklist`, `screenshot_loop_plan`. See README for config.

By Beatshredder Digital. MIT.
