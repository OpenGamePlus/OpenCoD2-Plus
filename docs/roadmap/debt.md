# Debt, risks and deferred decisions

Live list. Remove an entry when it is fixed (and record the fix in
`docs/ai/PROJECT_MEMORY.md`); add one when a phase leaves something open.

## Open risks

| Risk | Impact | Notes |
|---|---|---|
| Web build not run | its page may not reach a game: 65 symbols link undefined (`test/web_undefined.txt`, `CG_Init` among them) | `build_check.py web` builds it; nothing runs it in a browser |
| x64 clients not fully checked against the 32-bit ones | differences not yet seen | On real Windows (2026-11-28, RTX 5080, `d3d12`) the Win64 client at 353d167 listed 125 servers, hosted a local game, joined an online server and quit cleanly. Linux x64 draws effects and lights `mp_toujane` as 32-bit (`fx_test.py`, eye-level screenshots, llvmpipe). Win64 under a 64-bit Wine (which keeps data below 4 GB) gave on 2026-11-28 the same eye-level `mp_toujane` view as the 32-bit MinGW client under Wine (at most 13 per channel apart, 33 from the Linux client): the closer, bluer view is gone. Translucent effects sort by material address, so overlaps can blend in another order. The save-game `Archive` code still uses x86 offsets (unused in MP). ([ADR 0010](../architecture/adr/0010-64-bit-dedicated-server-without-the-engine.md)) |
| A cut HTTP download on Windows | checked on Linux and under Wine's WinINet, not Microsoft's | `CL_WWWDownload` compares the bytes received with the server's size: `win_wininet.c` takes a connection closed early as a finished transfer, so that comparison is what catches it. `www_download_test.py --truncate --wine` passes on the 32-bit client (the server's own download that follows takes over 4 minutes under Wine) |
| Client and server movement differ by 1 ULP on some frames | none measurable | OpenCoD2-Plus Server's `bgame` moved literals to float (`0.001f`, `0.4f`, `0.65f`), `src/PC/bgame` keeps doubles; far below `prediction_test.py`'s 0.1 miss. Both of `CoD2MP_s.exe`'s bgame copies (0x4f0000-0x500000 for cgame, 0x500000-0x520000 for the local game) load 0.001 (40 times), 0.4 (6) and 0.65 (6) only as floats, never as doubles; `PM_ClipVelocity`'s `* 0.001` is `fmul dword [0x5c3ec8]` (0x515448). The fix is `f` on `src/PC/bgame`'s inexact literals (about 250, many printed as `0.40000001`), checked against the binary function by function, which `prediction_test.py` cannot tell from today |
| `r_gfxApi d3d12` is full screen only | a windowed `d3d12` cannot be had | windowed D3D9On12 presents nothing on an RTX 5080 (discard, copy and flip; the back buffer holds the frame): `d3d12` always asks for exclusive full screen at the desktop's refresh, which shows it. The console logs a Present result other than S_OK. Not tried on other GPUs; if none of the first 120 presents returns S_OK the client falls back to `d3d9`, but a black frame that returns S_OK is not caught |
| `prediction_test.py --maxfps 60` gives about 500 misses of 1 unit in some runs | unknown | also at 20 Hz on the vendored server, and 0 in other runs of the same setup; 2026-11-02 against `main`'s server: 0 in two runs, 1.3's client 1 and 0; Windows sessions show few, so it may be the Linux client under llvmpipe |
| Water has no automated check | its waves could stop again unseen | checked by screenshots in `sps_island`, a custom map. `mp_harbor` shows its water from the spectator spot turned 180° left (`com_maxfps 20`, `cl_yawspeed 90`, `+left` 40 frames), but two frames of it differ little more with the waves than without: its snow (not behind `fx_enable`) moves too, `r_drawWater` is a cheat dvar the command line does not set, and the turn lands a little differently each run |
| Real Direct3D 9 path tested mostly under Wine | a driver may differ | users test natively on Windows |

## Accepted debt

| Item | Why accepted |
|---|---|
| The GL Linux client (`-DCOD2_LINUX_DXVK=OFF`) keeps stand-in shaders | the default `cod2_linux` draws the game's shaders on DXVK; the GL one is for machines without Vulkan |
| `fxRestart` takes hunk memory each time until the next map load | developer command; many restarts on one map end in a drop error |
| Server browser's find-player list indexes 1-based (`ui_main_mp.c`), by x86 byte offsets that are other fields on x64 | nothing starts that search, in the original either |
| Windows dedicated server prints only to its window, shows a message box on fatal errors | OpenCoD2-Plus Server's `src/win32`; scripts read the console log |

## Known gaps

| Gap | Where | Notes |
|---|---|---|
| Snow's `particle_cloud_outdoor` shader does not compile under Wine | Wine's d3dx9 cannot flatten an `if` | Microsoft's d3dx9 compiles it |
| Reverb tuned by numbers only | `src/snd_sdl/snd_reverb.c` | public EAX presets at a measured gain; not compared by ear with Miles |
| MP3 lengths are estimates | `src/snd_sdl/snd_stream.c` | from the first frame's bitrate: stock `073.mp3`, which is VBR, is off by up to 51%. Miles estimates from a bitrate too |
| Particle clouds look faint at low resolutions | flakes are 1.5 units, the GPU samples the 1×1 mip of their 4×4 texture | matches the data; not compared with the original at runtime |

## Deferred decisions

| Decision | Waiting on |
|---|---|
| An OpenGL 4.5 Core device | a new device behind `IDirect3DDevice9`: the Mac port's is legacy GL. vkd3d-shader turned all 194 shader compilations of a `mp_toujane` load into SPIR-V, which needs `GL_ARB_gl_spirv`; its GLSL target is experimental and off by default |

## Deliberate simplifications

| Simplification | Notes |
|---|---|
| Full screen on the Direct3D 9 path is a borderless desktop window with the frame stretched, not an exclusive mode change | resolution comes from `r_mode` as in the original |
| `ClickToContinue` not ported: 1.3's `IN_Frame` (`0x464b30`) posts a left click each frame while that dvar is set | nothing registers or sets it, in the game's data or the engine; porting it means emulating `IN_MouseEvent`'s button state |
| Shaders' `//` comments blanked before compiling | Wine's compiler rejects one after an `#include` |
