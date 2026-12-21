# Three.js + WebGPU recipe

Renderer: `WebGPURenderer` (three/webgpu), TSL for materials/shaders, WebGL fallback. ACESFilmicToneMapping, sRGB output, physically correct lights, exposure tuned for highlight roll-off. Soft shadows, contact hardening if available. SSAO/baked AO, bloom for emissive only, subtle vignette, DOF in menus/reveals only.

Lighting: one low directional key light (long shadows), hemisphere ambient (sky/ground bounce, never flat gray), depth fog + volumetric shafts (Tyndall), every visible source emits or fakes with emissive+point light, rim light on hero, HDRI environment (polyhaven.com/hdris) for PBR reflections.

Materials: PBR albedo+roughness+normal everywhere. Snow glitter + blue shadow tint; ice translucent fresnel; wood grain; stone normal detail + frost/moss in crevices; metal env-reflected with roughness maps; cloth sheen. Triplanar/vertex-color breakup, no tiling grid.

Water shader: animated normals, fresnel, refraction, depth attenuation (shallow clear, deep dark), caustics, edge foam, underwater camera state (fog shift, distortion). Ice: fresnel + sky/aurora reflection + glowing cracks.

Vegetation/props: instanced trees/rocks/grass/mounds, wind sway vertex shader, per-instance color variation, LOD. Ground detail everywhere camera looks.

Tooling: Tweakpane panel for light intensity, fog density, water waves, roughness. Playwright to capture fixed camera angles each round; compare same angles. Package single HTML where possible; instancing + texture compression for size/perf.
