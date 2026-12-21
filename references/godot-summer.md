# Godot / Summer Engine equivalents

| WebGPU/TSL | Godot/Summer |
|---|---|
| ACES tone mapping | Environment tonemap = ACES (or AgX), exposure tuned |
| HDRI env reflections | Sky + ambient/reflection source = sky, radiance |
| Volumetric fog/shafts | Volumetric fog + fog lights; light shaft meshes/fake cones where needed |
| SSAO | SSAO/SSIL in Environment (Forward+); baked AO / lightmap on mobile |
| Bloom | Glow in Environment, emissive threshold |
| TSL water | Spatial shader: fresnel, depth texture attenuation, refraction (screen texture), caustics texture scroll, foam by depth edge |
| Instancing | MultiMeshInstance3D for trees/rocks/grass |
| Tweakpane | Exported vars + debug panel scene, or editor remote tweak while running |
| Playwright screenshots | Fixed Camera3D rigs + viewport capture in editor/Local Play, same angles each round |

Mobile: Compatibility renderer limits apply; preserve lighting/shadows longest, cut particles/resolution first. Android export cannot join Summer-hosted Worlds until proven on a real phone; do not claim it.
Audio: Master bus only in web exports; measured peak proof. See audio-proof.md.
