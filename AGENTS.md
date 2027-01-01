# Dorm desk: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about the desk.

## Files

| File | What it is |
|---|---|
| `Dorm desk.json` | The recipe: every setting, part and position. **This is the master** |
| `Dorm desk.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Dorm desk** empty is under the middle of the desk, at floor level. The front faces -Y.
- **A place to write at:** `top front` is on top, at the middle of the front edge. It follows the height.
- **Collections:** `Dorm desk`. Ready-made versions are named after themselves, such as `Dorm desk open`. The empty inside is always `Dorm desk`.
- **The top surface** is at Height above the floor.
- **Pieces:** `Dorm desk, <part>`, such as `Dorm desk, drawer 1`, `Dorm desk, pencil drawer` and `Dorm desk, top`.

## Known traps

- **Things in a drawer don't move with it.** Parent them to that drawer's object.
- **Drawers stop** 10 cm before their full depth, so a high number may do nothing on a shallow desk.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them. Their drawers are fixed. Move one with both of its `slide, drawer` pieces and its pull.
- **Unused pieces are hidden, not deleted.** In `Dorm desk.blend`, drivers set `hide_render` and `hide_viewport`.

## Change it

Edit `Dorm desk.json`, then follow the shared guide. Check both drawer sides, 2 and 4 drawers, and the smallest and largest sizes with everything open.
