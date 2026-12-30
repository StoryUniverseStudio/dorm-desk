# Dorm desk

An adjustable university dorm desk for Blender, in oak with a laminate top and drawers that open.

![An oak dorm desk with three side drawers and a pencil drawer](images/preview.jpg)

- **Every drawer opens** on its own metal slides, with dovetailed corners inside
- **Adjustable:** size, drawer side, number of drawers, handles and colours
- **Every piece is separate:** top, edging, panels, drawers, slides, pulls and feet
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/dorm-desk
python3 asset-format/asset_tool.py fetch dorm-desk
```

Then append the collection with the desk's name from the file you need. Each desk has Hero, Standard and Background files, such as `Dorm desk open - Standard.blend`.

| Desk | Width | Faces: Hero, Standard, Background |
|---|---|---|
| Dorm desk | 107 cm (42 in) | 597,000, 51,000, 4,200 |
| Dorm desk open | The same, with three drawers part-way out | 597,000, 51,000, 4,200 |
| Dorm desk with pulls | 107 cm, honey oak, grey top, drawers on the right | 628,000, 53,000, 4,500 |
| Dorm desk narrow | 91 cm (36 in), two drawers, no pencil drawer | 504,000, 40,000, 2,300 |

They're 61 cm deep and 76 cm high. Move or turn one with its **Dorm desk** empty, which is at floor level. Made and tested in Blender 5.3. Older versions haven't been tested.

![The desk with drawers open](images/open.jpg)

![A desk with wire pulls, and a narrow one](images/versions.jpg)

## Changing it

Open `Dorm desk.blend`, select the **Dorm desk** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Width, Depth, Height | The size | 0.80 to 1.60 m, 0.45 to 0.80 m, 0.66 to 0.85 m |
| Drawer side | 0 is left, 1 is right | 0 or 1 |
| Drawers | Side drawers. The bottom one is deeper | 2 to 4 |
| Drawer 1 open to Drawer 4 open | How far each one is out, counted from the top | 0 to 0.45 m |
| Pencil drawer | 0 leaves out the slim one over your knees | 0 or 1 |
| Pencil drawer open | How far it's out | 0 to 0.45 m |
| Pulls | 0 has sloped tops for your fingers, 1 has wire pulls | 0 or 1 |
| Wood colour | Light, honey or brown | 0 to 2 |
| Top finish | Light oak, brown oak, maple, white, grey or black | 0 to 5 |
| Wear | Knocks and rubbed edges | 0 to 1 |

- **There's no shelf unit** for the top.
- **On a shallow desk,** drawers stop before they'd come off.

![Close-up of an open drawer](images/close-up.jpg)

## Where the design comes from

It's a common type of American university desk. The main size and the drawer sizes follow published furniture lists. The wood thicknesses, slides and other details are estimates, and it isn't a copy of any maker's desk.

## What it's made from

| Part | Repository |
|---|---|
| Drawers | [Drawer](https://github.com/StoryUniverseStudio/drawer) |
| Slides | [Drawer slide](https://github.com/StoryUniverseStudio/drawer-slide) |
| Top, edging and panels | [Sawn board](https://github.com/StoryUniverseStudio/sawn-board) |
| Wire pulls | [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) |
| Feet | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) |
| Wood | [Varnished oak](https://github.com/StoryUniverseStudio/wood-oak-varnished) |
| Laminate and plastic edging | [Laminate](https://github.com/StoryUniverseStudio/laminate) |
| Coating on the slides and pulls, and the plastic feet | [Powder coat](https://github.com/StoryUniverseStudio/powder-coat) |

## Rebuilding it

`python3 asset-format/asset_tool.py fetch dorm-desk --build` gets everything needed. Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

[Dorm chair](https://github.com/StoryUniverseStudio/dorm-chair) is made to go with it.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
