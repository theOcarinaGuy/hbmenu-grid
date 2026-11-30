# Upstream

hbmenu-grid is a layout variant of the Switch 2 port of nx-hbmenu.

* Upstream: https://github.com/ouncebrew/ounce-hbmenu (Switch 2 port of
  https://github.com/switchbrew/nx-hbmenu)
* Imported at commit `cb0696389bb10c668c37eabdfd455dde1d63ddaf` (2026-11-27)
* ISC licence (`LICENSE.md`), copyright the nx-hbmenu authors; `switch2/third_party/nanosvg` is zlib.

The first commit of this repository is the upstream code, unchanged. Every change after it is
this project's, so `git diff <first commit>` shows the whole difference.

## What hbmenu grid changes

- `common/menu.c`, `common/menu.h`: grid layout, preview placement, cartridge tiles.
- `common/theme.c`, `common/theme.h`: grid defaults (5x3) and the `tileStyle` key.
- `nx_main/main.c`: grid controls (D-pad, L/R, ZL/ZR).
- `nx_main/nx_touch.c`: tap-to-launch on the grid, drag and flick scrolling.
- `themes/`, `tools/make_cart_themes.py`: the bundled themes.
