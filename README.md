# RedOne64VR

![Star Wars: Rogue Squadron VR](screenshots/redone64vr.jpg)

**Star Wars: Rogue Squadron** (N64) on PC for VR headsets, with Spanish text. A fork of [RogueSquadron64Recomp](https://github.com/MikeSemicolonD/RogueSquadron64Recomp) v1.0.2 by [MikeSemicolonD](https://github.com/MikeSemicolonD), who made the recompilation and its VR mode; everything below the line is the original README.

**[Download](https://github.com/lokus77/RedOne64VR/releases/latest)** (Windows x64). You need your own ROM, USA v1.0.

Changes from the original:

- The Windows package is built with VR (OpenXR).
- Fixed the double image when turning the head in VR, in menus and in missions.
- Castilian Spanish: text, subtitles and menus, read from the player's own ROM.
- Option in the menus to invert the Y axis in flight.
- Optional higher-resolution PC textures (explosions, seven buildings, HUD icons), made from the player's own copy of the PC game.
- Floor and back wall in the X-wing's cockpit.
- VR controllers: Y enters and leaves the cockpit, the right grip rolls.
- The intro, the opening crawls and the cutscenes can be skipped the first time too (A, right trigger or Menu in VR).

**VR controllers**

![VR controllers](screenshots/controles_en.jpg)

| Control | Action |
| --- | --- |
| Left stick | Steer |
| Right / left trigger | Accelerate / brake |
| A / B | Lasers / secondary weapon |
| X | Special |
| Y | Cockpit view (press again to leave it) |
| Right grip | Roll |
| Left stick click | Switch view |
| Right stick click | Fire mode |
| Right stick up / down | Change your size (world scale) |
| Menu | Pause |

How to build it: [tools/redone64vr](tools/redone64vr/README.md).

---

### En español

**Star Wars: Rogue Squadron** (N64) en PC para visores VR y en castellano. Es un fork de [RogueSquadron64Recomp](https://github.com/MikeSemicolonD/RogueSquadron64Recomp) v1.0.2, de [MikeSemicolonD](https://github.com/MikeSemicolonD), autor de la recompilación y de su modo VR. **[Descarga](https://github.com/lokus77/RedOne64VR/releases/latest)** (Windows x64). Necesitas tu propia ROM, versión USA 1.0.

Cambios respecto al original:

- El paquete de Windows está compilado con VR (OpenXR).
- Corregida la vista doble en VR al girar la cabeza, en los menús y en las misiones.
- Castellano: textos, subtítulos y menús, leídos de la ROM del jugador.
- Opción en los menús para invertir el eje Y en vuelo.
- Texturas de PC opcionales en más resolución (explosiones, siete edificios e iconos del HUD), creadas desde la copia de PC del jugador.
- Suelo y mamparo trasero en la cabina del ala-X.
- Mandos VR: Y entra y sale de la cabina, y el grip derecho hace el alabeo.
- La intro, las letras y los vídeos se pueden saltar también la primera vez (A, gatillo derecho o Menú en VR).

**Mandos VR**

![Mandos VR](screenshots/controles_es.jpg)

| Control | Acción |
| --- | --- |
| Stick izquierdo | Pilotar |
| Gatillo derecho / izquierdo | Acelerar / frenar |
| A / B | Láser / arma secundaria |
| X | Especial |
| Y | Vista de cabina (otra pulsación para salir) |
| Grip derecho | Alabeo |
| Clic del stick izquierdo | Cambiar vista |
| Clic del stick derecho | Modo de fuego |
| Stick derecho arriba / abajo | Cambiar tu tamaño (escala del mundo) |
| Menú | Pausa |


## Minimum Requirements

<div align="center">

| Requirement | Details |
| --- | --- |
| **ROM** | Star Wars: Rogue Squadron (USA v1.0) `.z64`, `.v64` or `.n64` (xxHash3-64 `0x6B66A44153594DEA`) |

Virtual Desktop / Steam link / Metalink / other OpenXR 

</div>

## Features

#### Graphics

- **High resolutions:** high resolution options, with optional MSAA, SSAA or FXAA anti-aliasing & HDR.
- **Widescreen:** extends the screen (and camera FOV) beyond the old 4:3 aspect ratio.
- **Longer draw distance:** see much farther away by up to 8x the original, set with the DRAW DISTANCE slider in Display Settings. [Has some caveats](#draw-distance-caveats).
- **Frame Interpolation:** smooths the game's native ~30 fps to match your monitor's refresh rate.
- **Support for Texture packs:** RT64 texture-replacement packs load at startup.
- **Ray Tracing Support:** reflections, shadows, dynamic lights from lasers and explosions, and light shafts through fog. [Has some caveats](#ray-tracing-caveats).
- **60+ FPS:** run the game beyond the original's *near* 30 FPS limitations and use Vulkan to take it even higher.
- **VR Support:** completely immerse yourself in the game, viewing it like never before using OpenXR.

#### Input

- **Keyboard and mouse:** fly with the mouse and fire with the mouse buttons.
  - **Menu navigation with the Mouse:** ability to seamlessly select and control menu navigation exclusively with the mouse via cursor placement, LMB (Start) & RMB (Back)
- **Gamepads:** any SDL-supported controller works, with gamepad lightbar support.
  - **Gyro aiming:** turn on **GYRO STEERING** in Game Settings to aim by moving the controller. Tested on a DualSense; Steam Deck and Switch Pro are untested.
- **Flight sticks and H.O.T.A.S.:** use the throttle lever to set your speed, and twist or rudder roll.
- **Rumble:** the game's own Rumble Pak effects play on gamepads and force-feedback joysticks. Fully adjustable in `roguesq_input.json`.
- **Full rebinding:** press **F6** in-game to rebind actions, change sensitivity, adjust deadzones, and rumble settings OR use the [Controls Menu Mod](#mods). See [Controls](#controls).
- **Touch controls on Android:** tap menu and in-game buttons and fly with an on-screen stick. You can move and resize the buttons, and turn on 'gyro steering' to help fine-tune your aim.

#### Languages

- **English (en), German (de) and French (fr):** picked under **OPTIONS > LANGUAGE**. Added Spanish.  Affects menus, mission text and subtitles while voice acting remains in English.

#### Multiplayer (experimental)

- **Online two-player co-op:** host or join from a **MULTIPLAYER** page on the main menu. Your partner flies alongside you as a wingman, shares objectives, lives, and the mission result.
  - Multiplayer is shipped as a `multiplayer-native` mod. Uses [miniupnp](https://github.com/miniupnp/miniupnp) and a fork of [ENet](https://github.com/lsalzman/enet) called [ENet6](https://github.com/SirLynix/enet6).
  - See [docs/guides/multiplayer.md](docs/guides/multiplayer.md) for more details.
- **Ways to connect:** there is no official server. See [docs/guides/co-op-setup.md](docs/guides/co-op-setup.md) for more details.
  - **Direct:** works over LAN (with automatic discovery) and over the internet (with UPnP port forwarding).
  - **Wi-Fi Direct (Windows 10+, Linux, Android 10+):** play with no router. When there's no shared network, a nearby player who picks JOIN GAME joins the host's own Wi-Fi network automatically. (Android will ask to allow it) Linux needs NetworkManager and only hosts when it isn't already on a Wi-Fi network. Hosting on Linux or Android is untested. macOS doesn't support Wi-Fi Direct (macOS uses 'Network Sharing').
  - **Steam, using the `steam-relay` mod (Desktop ONLY):** with Steam running, HOST GAME lists your game on Steam, and JOIN GAME shows the open games to pick from (locked ones ask for their password). Steam sees the game as Spacewar (app id 480).
  - **Self-hosted relay server:** anyone can run `rs64_relay`, a small console server for Windows and Linux, and players type its address into the MULTIPLAYER address box, just like a friend's IP. The game remembers the server, HOST GAME lists games there and JOIN GAME shows them. Setup is in [docs/guides/relay-server.md](docs/guides/relay-server.md).

#### Mods

- **Mod support:** turn mods on and off in the **Mods** panel of the **F6** window OR the game's built-in Mod menu. (some might require resetting the game)
  - Developers can use [mods/platforms.json](mods/platforms.json) to automatically include mods in builds based on platform.
  - See [docs/guides/modding.md for modding info](docs/guides/modding.md).

## Running

Put `rogue_squadron.z64` (or `rogue_squadron.v64` / `rogue_squadron.n64`) in the working directory (the executable's folder when you double-click it) and launch. The ROM hash is checked and the ROM is imported on first launch.

### Controls

Quest/pico4 controllers.  You can use too Keyboard, mouse, gamepad, and flight sticks / H.O.T.A.S. all work; no controller is required. The keyboard and joystick defaults *for the most part* follow the PC version (*Rogue Squadron 3D*).

Actions are for the game's default **Luke** controller setting. The other controller presets in Options rearrange them.

#### Function Hotkeys

| Key | Action | Builds |
| --- | --- | --- |
| <kbd>F1</kbd> | RT64's ImGui overlay (configuration, texture dumping, per-call debugger, render-target view) | All (Release needs `--hle-dev-mode`) |
| <kbd>F2</kbd> | Toggle ray tracing | All |
| <kbd>F3</kbd> | ViewRDRAM mode | All |
| <kbd>F4</kbd> | Texture replacement | All |
| <kbd>F5</kbd> | In-game profiler HUD | All |
| <kbd>F6</kbd> | Controls window (rebinding, joysticks, rumble, mouse) | All |
| <kbd>F7</kbd> | FPS counter | All |
| <kbd>F8</kbd> | VR camera controls via Numpad + Mouse | All (with VR Mode ON) |
| <kbd>F9</kbd> / <kbd>Shift</kbd>+<kbd>F9</kbd> | Step forward / back through the ray tracing debug views | All |
| <kbd>F10</kbd> | Pause / resume the game on an exact frame | Debug |
| <kbd>F11</kbd> | Step one frame while paused | Debug |
| <kbd>F12</kbd> | Write a crash dump to `dumps/crash-dumps/` (Windows only) | All |
| <kbd>Print Screen</kbd> | RenderDoc frame capture (set `ROGUESQ_RENDERDOC=<path to renderdoc.dll>`, Windows only) | All |

- Can be be changed or turned off completely, under `hotkeys` in `roguesq_input.json` ([details](docs/guides/building-all-platforms.md)), can also be turned off for the session using `--no-hotkeys`.
- The current ray tracing debug view is named in a notice at the bottom right.
- Set `ROGUESQ_FULL_DUMP=1` for a full-memory crash dump.
- With RenderDoc loaded, **F12** also takes a capture alongside the crash dump. Launching from RenderDoc works too, without `ROGUESQ_RENDERDOC`.
- **F1** needs RT64 developer mode, on by default in Debug (`ROGUESQ_HLE_DEV_MODE=1` turns it on in Release).
- In Debug builds the RT64 inspector owns the ImGui overlay, so press **F1** before **F6**.

#### Rebinding controls

Rebind in-game under **Options > Controller Settings** (the **Controls Menu** mod, on by default), which lists the actions for the keyboard, gamepad, joystick or VR controller you open it with:

- Every action takes two bindings. Press left or right to pick a column; the selected one is shown in braces.
- **Combos:** hold one input and press another while rebinding to bind the pair, shown as `A - B`. While both are held, the combo replaces the second input's own binding.
- **Delete**, **Backspace** or holding **A** for 2 seconds clears a binding.

Or press **F6** for the **Controls** window:

- Click **Rebind** or **Add** on an action, then press a key or button or move an axis. **Clear** removes the selected binding.
- **Joysticks / H.O.T.A.S.** shows each joystick's axes live, with invert and deadzone settings.
- **Rumble** holds the rumble settings, plus mouse sensitivity and axis invert.

Bindings are saved to `roguesq_input.json` next to the executable.

## Status

#### Ray Tracing Caveats

- With Ray Tracing on, the following levels get light-shaft haze because I genuinely think they visually work better with it:
  - Search for the Nonnah
  - Imperial Construction Yard
  - Escape from Fest
  - Battle above Taloraan

- Stray/odd shadows in places mostly due to terrain or its edge geometry

- Shadows popping in and out because of geometry being culled when outside the camera's frustum. (Culling viewports have been increased/offset to alleviate this.)

- Reflections might not look completely accurate because of the nature of Screen Space Reflections
  - Battle for Calamari's intro cutscene doesn't reflect the explosion even though it is physically correct, since the explosion is near the camera's height and its mirror image falls below the screen. A potential solution would be an automated cubemap projection for each level done on the fly and have that be used as a fallback for when screen space reflections fall short.

#### Draw distance Caveats

- 'Search for the Nonnah' and 'Escape from Fest' keep their fog at a high draw distance. Every other level's fog moves out with the draw distance.
  - 'Search for the Nonnah' is intended to have heavy fog since the player is meant to search the level for the objective.
  - 'Escape from Fest' **needs it** because the AT-PTs for the mission spawn based on Player proximity.

- Nearby hills can show a sharp outline against the fog wall.

- Buildings, turrets and units the game hasn't woken yet show in their starting pose, frozen until you get within the game's own range (about `1.5x`).

- There will be situations where Ties or Bombers appear to be stationary or might even move a little before being 'activated' once you get close enough to them. Since spawning of NPCs occurs based on player proximity, extending that distance could negatively affect gameplay so 'imposters'/'stand-ins' are used to display structures and NPCs at a distance in order to perserve gameplay.

- With LEGACY TERRAIN on (Display Settings > ADVANCED), the draw distance is capped at `1.3x` for performance reasons.

- Draw distance will change on the fly relative to the intro/outro cutscene being played. Fog works in the same way. This is to maintain the original look/vision for the cutscenes. Mid-game cutscenes however will use the user's set draw distance.

### Game specific Issues

> [!IMPORTANT]
> **Game Issues** are issues that have been in the game since release.
>
> Game Issues are less of a priority since fixing them might take away the charm that those rough edges bring.
>
> Game Issues should be fixed with Mods instead of fixing it through the recomp. which can affect all users who play expecting the base experience.

- During cutscenes NPCs or ships might pop in and out or stop moving in general, which is very noticeable when in Widescreen since you can see beyond the game's original aspect ratio. This is normal cutscene behavior.

- Turrets and structures aren't always uniformly connected to the ground, showing a gap between the structure and the ground.

- Some CPU performance hitching and slowdown (~20fps) in spots (although not as bad as the real N64 game). This is expected since the game is very CPU heavy with a lot of systems running off of counters based on a variable timestep. *CPU heavy* in the sense that the game has its own internal scheduler meaning the majority of the time it's actually waiting on a counter or something to 'finish'. Raising the FPS limit and turning off frame interpolation alleviates this issue.

- Frame rate seems to drop temporarily when the game initially loads into the Profile Select menu (menu transition animations look choppy for a few ms) due to glyphs, graphics and sounds loading in on the fly when menus load.

- Cutscenes have screen sizes of varying widths with *some* cutscenes having black bars on the sides or additional padding.

- Some enemies pop in at a distance because the game spawns them in view whereas the original fog + draw distance would hide most of this.

- Shooting at the lava or colliding against the ground in Raid on Sullust produces fireballs that look dim/muted compared to the other bigger lava explosion effects in the level.

- Textures that are tiled or used in a gridlike form look smoother and lighter than the ones around them, almost like a faint shadow and/or they don't align perfectly. This is because of the textures themselves, not the recomp.

- The select craft text and description font changes when it fades in/out making the text look a little more aliased than the text that displays normally.

- Button doesn't respond to input during the first few frames when it is highlighted.

- The background images used during the credits sequence AND showroom menu really **is** *that* blurry with visible artifacts everywhere.

- Lasers + missiles popping out of existence due to the number of them being generated at once. This is the game's normal pooled object behavior. There's a larger-object-pool mod that extends this limit.

- During the end sequence a few firework effects (After 4 go off in sequence and are visible on screen) don't display.

- Camera jitter after the player dies, spirals out and hits the ground while the camera is over a sharp incline.

- A craft's ground shadow can show as a thin dark line stretching down the screen, when part of the shadow picks up the wrong ground height (e.g. the Beggar's Canyon ending near the landing pad).

- Objects (static blue units) on radar will pop in and out when out of view of the player.

- The first AT-AT seen during Imperial Ship Yard will only continue walking for as long as the player is in range and will reset it's position when the player gets far enough. (One of many cases where NPC behavior depends on player proximity)

## Building


### VR

> [!IMPORTANT]
> Tested on a Pico4Ultra with Virtual Desktop.

- **Build:** configure with `-DRS64_OPENXR=ON`. VR needs the Vulkan renderer.
- **Start:** launch with `--preset vr` to use the [vr video preset](video-presets/vr/roguesq_video.json), which starts in the headset with settings that hold the headset's frame rate. Without a headset or runtime the game starts flat.
- **Headsets:** choosing the OpenXR runtime, SteamVR and Vive setup, and the Index and Vive controller layouts are in [VR headsets](docs/guides/building-all-platforms.md#what-players-need).
- **Your size:** push the right thumbstick up to grow or down to shrink until the cockpit feels right. Missions, the menus' 3D scenes (the hangar) and cutscenes each keep their own size, saved as `vrScale`, `vrScaleMenus` and `vrScaleCutscenes`.
- Missions, cutscenes and SELECT LEVEL are in stereoscopic 3D while the menus and results screens show on a virtual screen in front of you.

`ROGUESQ_LOG_VR=1` logs how each headset frame was filled every 2 seconds.


## License

The code in this repository (the host runtime, patches, hooks, mods, tools and docs) is licensed under [GPL-3.0](LICENSE).

The license covers only that code. **The game itself is not part of this project and is not covered by it:** this repository contains no ROM data, no game code and no game assets. The recompiled code is generated from the ROM at build time and is never committed. Release builds include that compiled code but no ROM data or game assets. You need a legally obtained copy of the game.

Star Wars and Rogue Squadron are trademarks of Lucasfilm Ltd. This is an unofficial hobby project with **no** association with, sponsorship by or endorsement from Nintendo, Disney, Lucasfilm (including Lucasfilm Games, formerly LucasArts), "Factor 5, Inc."/"Factor5 GmbH" or "Eggebrecht, Engel, Schmidt GbR".
