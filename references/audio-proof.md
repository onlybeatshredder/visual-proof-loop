# Audio proof (Godot web + general)

- Route players straight to Master in Godot web exports. Runtime-created bus (`AudioServer.add_bus()`) measured silent in Godot 4.7.2 web; retest after engine upgrades before relying on it.
- Run deployed build in real browser, simulate unlock tap, reach the screen where music plays, measure analyser peak on destination. Record nonzero peak for music and a representative effect.
- Check persisted mute/volume settings and console in same run. Bisect with minimal project when output is zero.
- Serve html/js/wasm/pck with Cache-Control: no-cache; verify headers + fresh version marker live; unique artifact names.
- Report measured peak + browser run + cache result. Audibility proven is not quality proven; user's phone listen judges the mix.
