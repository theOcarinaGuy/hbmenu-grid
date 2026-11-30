<div align="center">

# hbmenu grid

**See all your Switch 2 homebrew at once.**

A grid layout for the Switch 2 Homebrew Menu, with optional game-cartridge themes.

![hbmenu grid, Night theme](docs/screenshots/hbmenu-grid-1-night.png)

</div>

---

## The problem

The Homebrew Menu shows your apps in **one long horizontal row**, with about six visible at a time.
Once you have twenty or thirty apps, finding one means scrolling sideways past all the others,
and you never get an overview of what's installed.

## The fix

**hbmenu grid** lays your apps out in **rows and columns**: 15 on screen at once (5 × 3), with
the selected app's big icon, name, author and version on the right. You can scroll through the
rows with the D-pad, the shoulder buttons or a finger swipe. Everything else works exactly
as in the normal hbmenu.

<table>
<tr>
<td width="50%"><img src="docs/screenshots/hbmenu-grid-2-sunset-scrolled.png" alt="Sunset theme, scrolled to rows 2-4"></td>
<td width="50%"><img src="docs/screenshots/hbmenu-grid-3-shelf.png" alt="Shelf theme"></td>
</tr>
<tr>
<td align="center"><sub><b>Sunset</b>, scrolled down: "rows 2-4 of 5"</sub></td>
<td align="center"><sub><b>Shelf</b>, apps sitting on wooden shelves</sub></td>
</tr>
</table>

## Features

- **Grid layout**: 5 columns × 3 rows by default, configurable per theme.
- **Live preview**: the selected app's large icon, name, author and version, beside the grid.
- **Touch scrolling**: drag the grid up or down with your finger, or flick it to jump a few rows.
  Tap a tile to launch it.
- **Cartridge tiles** (optional): every app drawn as a little game cart that lifts and glows
  when selected. Three themes are included: **Night**, **Shelf** and **Sunset**.
- **Row counter**: "rows 2-4 of 5" under the grid, so you always know where you are.
- **Backward compatible**: themes made for the normal hbmenu still work. A theme with a single-row
  layout shows the original scrolling strip.
- Built for **Switch 2** with the Switch 2 devkit: GPU (Vulkan) rendering at the console's native
  resolution, the same as the [ounce-hbmenu](https://github.com/ouncebrew/ounce-hbmenu) port it's based on.

## Controls

| Input | Action |
|---|---|
| D-pad / left stick ← → | Previous / next app |
| D-pad / left stick ↑ ↓ | Up / down one row |
| **L / R** | Scroll the view one row (the selection moves with it) |
| **ZL / ZR** | Up / down one page |
| **Swipe up / down on the grid** | Scroll the rows; a quick flick goes further |
| Tap a tile | Launch it |
| A / B / X / Y / − / + | Same as the normal hbmenu (launch, back, star, netloader, themes, exit) |

## Install

> **Requires a Switch 2 running [kaiHEN](https://github.com/ouncebrew/kaihen)** (the menu is
> loaded by `ounce-hbloader`). It is not for the original Switch.

1. **Back up your current menu**: copy `sdmc:/hbmenu.nro` off the SD card (or rename it to
   `hbmenu-original.nro`).
2. Download `hbmenu.nro` from the [latest release](../../releases/latest) and put it at the
   **root** of the SD card, as `sdmc:/hbmenu.nro`.
3. Start the Homebrew Menu as usual. The title bar reads **hbmenu v3.6.1 grid**.

The grid is on by default, with no theme needed.

**To go back**, put your original `hbmenu.nro` back in place.

> [!NOTE]
> Want to try it first without replacing anything? Copy it to `sdmc:/switch/hbmenu-grid/hbmenu-grid.nro`
> and launch it from your current menu like any other app.

## Themes

Download the theme `.zip` files from the release and copy them, **still zipped**, to:

```
sdmc:/config/nx-hbmenu/themes/
```

Then press **−** in the menu to open the Theme Menu and pick one.

| Theme | Look |
|---|---|
| `carts-night.zip` | Cartridges under a starry night sky with a moon |
| `carts-shelf.zip` | Cartridges sitting on wooden shelves |
| `carts-sunset.zip` | Cartridges over a warm sunset and hills |
| `grid.cfg` | The plain 5 × 3 grid with the default look (the built-in layout, as a theme) |

> [!WARNING]
> **Going back to the stock menu?** The stock hbmenu reads the same
> `sdmc:/config/nx-hbmenu/settings.cfg`, but it does not understand the grid keys
> (`menuListTiles`, `tileStyle`, `backgroundImage`). If a grid theme is selected, it draws the
> tiles from `menuList` only, so they pile up and the cartridge frames and background do not
> appear — it looks broken, though nothing is. Before you put the stock `hbmenu.nro` back,
> press **−** and pick a plain theme, or delete `sdmc:/config/nx-hbmenu/settings.cfg`.

The cart backgrounds are drawn from scratch by [`tools/make_cart_themes.py`](tools/make_cart_themes.py),
with no outside artwork. Run `python3 tools/make_cart_themes.py` (needs Pillow) to rebuild them.

### Make your own grid theme

Any hbmenu theme becomes a grid theme with these layout keys:

```cfg
layout = {
    // top-left tile; posEnd = distance from one tile to the next [x, y]
    menuList      = { posStart = [40, 118]; posEnd = [140, 168]; size = [120, 152]; };
    // grid size [columns, rows]; rows of 0 or 1 = the original single row
    menuListTiles = { posEnd = [5, 3]; };
    // optional: draw tiles as game cartridges
    tileStyle     = "cart";
};
```

The preview on the right is placed automatically in the space beside the grid.

## Build

With the Switch 2 devkit image ([ounce-devkit](https://github.com/ouncebrew/ounce-devkit)) in Docker:

```sh
docker run --rm -v "$PWD":/build/hbmenu-grid -w /build/hbmenu-grid ounce-devkit \
    make -f switch2/Makefile
# -> build/nro/nro/hbmenu.nro
```

or `docker build --output out .`, or `make -f switch2/Makefile` with the devkit installed locally.
More in [`switch2/README.md`](switch2/README.md).

## Credits

- **[nx-hbmenu](https://github.com/switchbrew/nx-hbmenu)** by switchbrew: the Homebrew Menu itself.
  Its original README is kept in [`docs/README-nx-hbmenu.md`](docs/README-nx-hbmenu.md).
- **[ounce-hbmenu](https://github.com/ouncebrew/ounce-hbmenu)** by ouncebrew: the Switch 2 port.
  hbmenu grid starts from its commit `cb06963`. The first commit of this repository is that code,
  unchanged, so `git diff 179d5a7` shows everything hbmenu grid adds. See [`UPSTREAM.md`](UPSTREAM.md).
- **[kaiHEN](https://github.com/ouncebrew/kaihen)**: what makes Switch 2 homebrew possible.
- Grid layout, touch scrolling and cartridge themes by **TheOcarinaGuy**.

## Support

hbmenu grid is free and always will be. If it saves you some time and you'd like to say thanks,
you can buy me a coffee:

<a href="https://buymeacoffee.com/theocarinaguy"><img src="https://img.shields.io/badge/Buy%20me%20a%20coffee-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black" alt="Buy me a coffee"></a>

Bug reports and ideas are just as welcome, in [Issues](../../issues).

## License

ISC, the same as upstream ([`LICENSE.md`](LICENSE.md)). `switch2/third_party/nanosvg` is under
its zlib license.

> [!WARNING]
> This replaces the menu you launch all your homebrew from. Keep a copy of your original
> `hbmenu.nro` so you can always put it back. It is provided as is, with no warranty. Use it at your own risk.
