# Dorm room: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about the room.

## Files

| File | What it is |
|---|---|
| `Dorm room.json` | The recipe: every setting, part and position. **This is the master** |
| `Dorm room.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Dorm room** empty is in the middle of the floor. The window is towards +Y and the door towards -Y.
- **Collections:** `Dorm room`. Ready-made versions are named after themselves, such as `Dorm room half furnished`. Each piece of furniture has its own collection inside, such as `Dorm room, left bed`.
- **The door turns** with the empty `Dorm room, door`, also in ready-made versions. The empty is on the hinge pins, and carries the door side of each hinge. In ready-made versions, its `motion` property gives the limits.
- **The window slides** along X with the empty `Dorm room, window pane`, also in ready-made versions, where its `motion` property gives the limits.
- **The blind is fixed** in ready-made versions. Set how it hangs before making one.
- **Pieces:** `Dorm room, <thing>`, such as `Dorm room, left laptop`. Pieces of furniture are `Dorm room, <furniture>, <part>`.
- **Move furniture** with the empty in its collection, such as `Dorm room, left desk`.

## Known traps

- **Angles are in radians** in scripts.
- **In `Dorm room.blend`, drivers place the furniture.** Delete the location drivers of a piece before you move it.
- **Bedding rests on the bed's steel frame,** so they touch. So do hinges and the door, and anything plugged in.
- **Cords are curve objects** in `Dorm room.blend`, and meshes in ready-made versions.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.
- **Unused pieces are hidden, not deleted.** In `Dorm room.blend`, drivers set `hide_render` and `hide_viewport`.

## Change it

Edit `Dorm room.json`, then follow the shared guide. Check one person and two, the smallest and largest rooms, and the door from shut to open. Nothing should run into anything else.
