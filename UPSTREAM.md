# Upstream

hbmenu-grid is a layout variant of the Switch 2 port of nx-hbmenu.

* Upstream: https://github.com/ouncebrew/ounce-hbmenu (Switch 2 port of
  https://github.com/switchbrew/nx-hbmenu)
* Imported at commit `cb0696389bb10c668c37eabdfd455dde1d63ddaf` (2026-11-27)
* ISC licence (`LICENSE.md`), copyright the nx-hbmenu authors; `switch2/third_party/nanosvg` is zlib.

The first commit of this repository is the upstream code, unchanged. Every change after it is
this project's, so `git diff <first commit>` shows the whole difference.

## State (2026-11-29)

- Installed on the console as the main menu (`sdmc:/hbmenu.nro`, build of `7d74fb3`, 2026-11-30; previous build backed up in `backups/hbmenu-before-7d74fb3.nro`), theme
  `carts-night.zip`. Stock menu kept at `/switch/hbmenu-original/` and backed up off-console.
- Themes: `themes/grid.cfg` (plain 5x3 grid) and `themes/carts/*.zip` (cartridge tiles +
  backgrounds, rebuilt with `python3 tools/make_cart_themes.py`).
- Install: upload to a temp name, compare, then delete + rename onto `/hbmenu.nro`.
- Ideas not done: per-app cart colours from the icon; original art before any public release.
