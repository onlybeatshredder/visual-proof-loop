# Failure checklist — if any appear in a screenshot, it is not done

## Lighting
- Flat single-color surfaces, no texture variation
- Gray ambient wash, black unlit undersides with no detail
- White clipped sky/highlights, no ACES roll-off
- Visible light sources that emit no light; characters with no shadow; character blends into background (no rim light)

## Materials / world
- Visible texture tiling grid; empty flat ground; floating objects; green-cone trees
- Water that is a blue transparent plane (no fresnel/refraction/caustics/depth attenuation)
- Fog that is a solid wall of one color; no foreground/midground/background layers

## Characters / UI
- T-pose frames, sliding feet, clipping through ground/props
- UI covering the action; text below WCAG AA contrast; no visible focus state
- Core experience frozen under prefers-reduced-motion

## Audio (measured, not assumed)
- Zero analyser peak after unlock tap; music far below SFX on phone speaker; stale cached build served

## Verification gate
- Fewer than 3 screenshot rounds, angles changed between rounds, no mobile viewport shot, no final screenshots attached = not verified.
