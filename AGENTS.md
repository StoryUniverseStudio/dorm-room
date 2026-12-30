# Dorm room: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Dorm room.blend` | The adjustable assembly |
| `Dorm room - *.blend`, `Dorm room half furnished - *.blend` | Ready-made, as plain meshes |
| `source/dorm_room.py` | Where every piece goes. **This is the master** |
| `source/finish.py` | Swaps the colours |
| `source/live.py` | Turns sizes into drivers. The same file is in our other assemblies |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Dorm room.blend", link=False) as (src, dst):
    dst.collections = ["Dorm room"]
bpy.context.scene.collection.children.link(dst.collections[0])
room = bpy.data.objects["Dorm room"]
room["Width"] = 4.2
room["Door open"] = 1.2
room["Wall colour"] = 2
room.update_tag()
bpy.context.view_layer.update()
```

- **Call `update_tag()`** after setting values from a script, or nothing moves.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or its parts and materials are missing.
- Units are metres.

## What to rely on

- **Origin:** the **Dorm room** empty is in the middle of the floor. The window is towards +Y and the door towards -Y.
- **Collections:** named after the room. Each piece of furniture has its own collection inside, such as `Dorm room, left bed`.
- **The door turns** with the empty `Dorm room, door`, also in the ready-made files. The empty is on the hinge pins, and carries the door side of each hinge.
- **Pieces:** `Dorm room, <thing>`, such as `Dorm room, left laptop`. Pieces of furniture are `Dorm room, <furniture>, <part>`.
- **Move furniture** with the empty in its collection, such as `Dorm room, left desk`.

## Known traps

- **Everything is linked, not copied.** To change a part, change its own repository. Ready-made files here store only the shapes that no other file has.
- **To use it inside something else,** link its collection and make a library override, with `collection.override_hierarchy_create(scene, view_layer, do_fully_editable=True)`. Changed settings are then kept. To hide it, set or drive **Shown** on its control object. Drivers added to its other pieces are lost when the file is saved.
- **Angles are in radians** in scripts.
- **In `Dorm room.blend`, drivers place the furniture.** Delete the location drivers of a piece before you move it.
- **Bedding rests on the bed's steel frame,** so they touch. So do hinges and the door, and anything plugged in.
- **Cords are curve objects** in `Dorm room.blend`, and meshes in the ready-made files.
- **Unused pieces are hidden, not deleted.** In `Dorm room.blend`, drivers set `hide_render` and `hide_viewport`.
- **Two in one scene** need the second one's names, because Blender adds `.001`.
- **Drivers must stay simple,** or they stop working on other computers.

## Change it

1. To change the shape of a part, change that part's repository. To change what goes where, edit `source/dorm_room.py`.
2. Get every repository it needs with `asset_tool.py fetch dorm-room --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps.
4. Check one person and two, the smallest and largest rooms, and the door from shut to open. Nothing should run into anything else.
5. Keep object, collection and setting names the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
