# RUN.world AAA graphics prompt
Paste after your game prompt, or as a follow-up improvement prompt on an existing build. Works for Thawbreaker or any RUN game. Swap the scene nouns for your game.

## Paste this

Now do a full graphics pass. The goal is cinematic AAA quality in the browser, like a high-end Three.js WebGPU demo scene. Do not stop at the first version. Render the game, take screenshots from at least 4 camera positions (spawn view, gameplay close-up, wide establishing shot, low angle hero shot), inspect the screenshots yourself, fix what looks flat, cheap, or broken, and repeat until every screenshot looks like a polished game key art frame. Show me the final screenshots.

RENDERER AND PIPELINE:
Use the highest quality renderer available, WebGPU if supported with WebGL fallback. ACES filmic tone mapping, correct sRGB output, physically correct light intensities, exposure tuned so highlights roll off instead of clipping white. Enable shadows with soft filtering, contact hardening if available, shadow map resolution high enough that edges do not crawl. Enable ambient occlusion (SSAO or baked AO in materials), bloom/glow for emissive and magical elements only, subtle vignette, and depth of field only in menus and reveals, never during gameplay aiming.

LIGHTING (this is where realism lives):
One strong directional key light (sun or moon) with warm or cool color, angled low for long dramatic shadows. Hemisphere ambient light, sky color above, ground bounce color below, never flat gray ambient. Fog with depth-based color, volumetric light shafts through trees, buildings, or cave openings where the scene allows. Every light source in the world that the player can see (lanterns, forge, beacon, magic) must actually emit light or fake it with emissive plus a point light. Rim light on the player character so they pop from the background at all times. Environment reflections from an HDRI or generated environment map so metal, ice, and wet surfaces reflect the world, not black.

MATERIALS (PBR, no flat colors):
Every surface uses physically based materials with albedo, roughness, and normal detail. Snow sparkles with glitter noise and blue shadow tint, footprints and dug holes darken and compress. Ice is translucent with fresnel reflection, cracks glow faintly from below. Wood has grain and roughness variation. Stone has normal-mapped detail and moss or frost in crevices. Metal reflects environment with roughness maps, never mirror chrome unless it is a blade. Cloth and fur use sheen if supported. No surface may be a single flat color with no texture variation. Vertex color or triplanar detail to break tiling repetition.

WATER AND ICE:
Water is a shader, not a transparent texture: animated surface waves with normal detail, fresnel reflection that strengthens at grazing angles, refraction of what is under the surface, depth-based color attenuation (shallow clear, deep dark blue-green), caustics light patterns on the bottom, foam at edges and around objects, and a visual change when the camera goes underwater (fog color shift, distortion, muffled palette). Frozen surfaces get the ice treatment above plus reflections of sky and aurora or sun.

VEGETATION AND PROPS:
Trees are high detail with layered branches or cards with alpha-tested leaves, wind sway in vertex shader, color variation per instance. Use instanced rendering for trees, rocks, grass, snow mounds, and particles so density is high without killing frame rate. LOD levels so distant objects simplify instead of popping. Ground detail everywhere the camera looks: rocks, drifts, grass tufts, debris, tracks. Empty flat ground is a failure.

PARTICLES AND ATMOSPHERE:
Falling snow or rain with wind, dust motes in light shafts, breath fog on characters in cold scenes, sparkles on magic, explosion of snow and debris on dig or impact, loot glow beams. Particles must be lit or color-matched to the scene, never pure white squares. Blizzard or storm walls are layered fog plus particles plus sound, readable as danger from far away.

CHARACTERS:
Stylized but high detail: big readable silhouettes, expressive faces, rim light, soft shadows under feet (blob shadow minimum, real shadow preferred), cloth and hair secondary motion, squash and stretch on jumps and impacts, anticipation and follow-through on every animation. No T-pose frames, no sliding feet, no clipping through ground or props. The mascot character gets emissive accents and a light trail so it reads in every screenshot.

CAMERA AND COMPOSITION:
Gameplay camera frames the player in lower third with the objective visible. FOV tuned per scene, slight FOV kick on sprint and boost. Camera shake small and purposeful on impacts and reveals, never constant. Every screenshot angle must have foreground, midground, and background layers. If a screenshot looks flat, fix composition before adding detail.

PERFORMANCE (non-negotiable):
60fps on a mid-range Android phone. Instancing, LOD, texture compression, pooled particles, no per-frame allocations, capped pixel ratio with dynamic resolution if frame rate drops. Quality settings auto-detect: high, medium, low, with lighting and shadows preserved longest, particle counts and resolution reduced first. The game must still look good on medium, not broken.

VERIFICATION LOOP (do this, do not skip):
1. Render and screenshot 4 angles. 2. Inspect each screenshot for: flat lighting, clipped highlights, black shadows with no detail, tiling textures, empty ground, floating objects, missing shadows, dull water, characters blending into background. 3. Fix the worst issue, re-render, re-screenshot same angles. 4. Repeat at least 3 full rounds. 5. Check a mobile portrait viewport screenshot too. 6. Only then report done, with final screenshots attached and a list of what each round fixed.

FAILURE CONDITIONS, if any of these appear in a screenshot it is not done: flat single-color surfaces, gray ambient wash, white clipped sky, black unlit undersides, visible texture tiling grid, trees that are green cones, water that is a blue transparent plane, characters with no shadow, fog that is a solid wall of one color, UI covering the action.
