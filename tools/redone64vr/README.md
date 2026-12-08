# RedOne64VR

What this fork adds to the original build, for Windows x64.

## Building

1. Set the project up as in the original [README](../../README.md), with its submodules and your own ROM.
2. Apply the renderer changes. `lib/rt64` stays at the original's commit (`4447cab4`), and the fork's changes to it are in `rt64.patch`:

   ```
   git -C lib/rt64 apply ../../tools/redone64vr/rt64.patch
   ```

3. Configure with `-DRS64_OPENXR=ON` and build `RogueSquadron64Recomp` in Release into `build`.
4. `tools/redone64vr/empaquetar.ps1` makes the zip in `build/packages`.

## Files

| File | What it does |
| --- | --- |
| `rt64.patch` | VR: each eye is moved to the pose of the headset frame that shows it, the menus' screen is drawn into the eye images, and frames follow the headset's rate. MIT, as RT64. |
| `generar_lang_es.py` | Writes `mods/lang-es`: own translations, corrections and glyphs. The rest of the Spanish text is read from the ROM by the game. |
| `etiquetas_menu.mjs` | Adds the Spanish labels to the bundled menu mods. |
| `suelo_ala_x.py` | Writes `mods/suelo-ala-x`, a BPS patch of the X-wing's cockpit. |
| `paquete/` | Launchers and instructions that go in the zip, and `herramientas/crear_texturas_pc.ps1`, which makes the PC texture pack from the player's own copy of the PC game. |
