# Dorm room

An adjustable, fully furnished college dorm room for Blender, as it might have looked in about 2005.

![A dorm room with two beds, desks, computers, lamps and posters, with light coming through the blinds](images/preview.jpg)

- **For one person or two:** beds, bedding, desks, chairs, dressers, wardrobes, a shared fridge and a microwave
- **Lived in:** a laptop, a desktop computer with speakers and a mouse mat, a printer, a webcam, phones, a music player, books, notebooks, stationery, mugs, lamps, bins and posters
- **The room is adjustable:** width, length, height and colours, and the furniture stays against the walls
- **Things move:** the door on its hinges, the window and the blind
- **Plugged in:** the lamps, computers, printer, speakers and webcam have cords and cables that really connect
- **Every piece is separate,** so you can move, change or delete any of them
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/dorm-room
python3 asset-format/asset_tool.py fetch dorm-room
```

Then link or append the **Dorm room** collection from `Dorm room.blend`. It has no scripts inside.

It's 3.66 × 5.18 m (12 × 17 ft) and 2.44 m (8 ft) high. Move or turn it with its **Dorm room** empty, in the middle of the floor. **The ceiling lights really shine,** but for daylight, add a sun and a sky outside the window. Made and tested in Blender 5.3. Older versions haven't been tested.

![Looking back towards the door](images/door.jpg)

![The left side, with a laptop on the desk and an open backpack on the floor](images/left.jpg)

## Changing it

Open `Dorm room.blend`, select the **Dorm room** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Width, Length, Height | The size of the room | 3.5 to 8 m, 5.1 to 12 m, 2.3 to 4 m |
| People | Where the furniture is | 1 left side, 2 both sides |
| Door open | Into the room | 0 to 100° |
| Window open | How far it has slid | 0 to 1 |
| Blind lowered | 0 is fully raised | 0 to 1 |
| Blind tilt | 0 lets in the most light | -77 to 77° |
| Wall colour | The paint on the blocks | 0 cream, 1 white, 2 pale blue, 3 pale yellow |
| Floor colour | The floor tiles | 0 beige, 1 grey, 2 white |
| Door mirror | A long mirror on the inside of the door | 0 off, 1 on |
| Alarm clock | A clock radio on the left dresser | 0 off, 1 on |
| Clock hour, Clock minute | The time on the clock and the microwave. 13 shows 1, with the PM light on the clock | 0 to 23, 0 to 59 |
| Microwave | On top of the fridge. The mug and cans move down when it's off | 0 off, 1 on |
| Printer | On the left dresser, joined to the laptop | 0 off, 1 on |
| Speakers | On each side of the monitor on the right desk | 0 off, 1 on |
| Mouse mat | On the right desk | 0 off, 1 on |
| Stationery | A stapler, sticky notes and paper clips on the left. Sticky tape and scissors on the right | 0 off, 1 on |
| Rug | Between the beds | 0 off, 1 on |
| Solid rug | Solid tufts on the rug, for exports that can't use hair strands. They add 8 million faces at Hero | 0 off, 1 on |

- **The furniture has fixed shapes here.** To open a drawer or change a colour, use the adjustable file from that furniture's own repository.
- **To move a cord,** edit the points of its curve in `Dorm room.blend`.
- **There's nothing outside the window.**
- **The ready-made rooms can't be resized.** Use `Dorm room.blend` for that.

![The right side, with a striped comforter and a backpack lying on its back](images/right.jpg)

![Close-up of the desk](images/desk.jpg)

![A desktop computer on the other desk, with speakers and a mouse mat](images/computer.jpg)

![A music player, earphones and scissors on a dresser](images/player.jpg)

![The printer and an alarm clock on the left dresser](images/clock.jpg)

![A white microwave on the mini fridge, under the window](images/microwave.jpg)

![The printer, an alarm clock, CD cases, books and a stapler on the left side](images/clutter.jpg)

![Close-up of the bed](images/bed.jpg)

## Where the design comes from

It isn't a copy of a real room. The vinyl tile floor and painted block walls are both in New York's [residence hall guidelines](https://www.dasny.org/sites/default/files/inline-files/DASNY_College_and_University_Residence_Hall_Design_Guidelines.pdf). The size and layout of the room are estimates. The sources for each item are in its own repository.

## What it's made from

| Part | Repository |
|---|---|
| Beds and bedding | [Dorm bed](https://github.com/StoryUniverseStudio/dorm-bed), [Mattress](https://github.com/StoryUniverseStudio/mattress) and [Bedding](https://github.com/StoryUniverseStudio/bedding) |
| Furniture | [Dorm desk](https://github.com/StoryUniverseStudio/dorm-desk), [Dorm chair](https://github.com/StoryUniverseStudio/dorm-chair), [Dorm dresser](https://github.com/StoryUniverseStudio/dorm-dresser) and [Dorm wardrobe](https://github.com/StoryUniverseStudio/dorm-wardrobe) |
| Fridge and microwave | [Mini fridge](https://github.com/StoryUniverseStudio/mini-fridge) and [Microwave](https://github.com/StoryUniverseStudio/microwave) |
| Walls, floor and ceiling | [Block wall](https://github.com/StoryUniverseStudio/block-wall), [Tile floor](https://github.com/StoryUniverseStudio/tile-floor), [Suspended ceiling](https://github.com/StoryUniverseStudio/suspended-ceiling) and [Cove base](https://github.com/StoryUniverseStudio/cove-base) |
| Door | [Door frame](https://github.com/StoryUniverseStudio/door-frame), [Flush door](https://github.com/StoryUniverseStudio/flush-door), [Door hinge](https://github.com/StoryUniverseStudio/door-hinge) and [Lever handle](https://github.com/StoryUniverseStudio/lever-handle) |
| Mirror | [Framed mirror](https://github.com/StoryUniverseStudio/framed-mirror) |
| Window | [Sliding window](https://github.com/StoryUniverseStudio/sliding-window) and [Mini blind](https://github.com/StoryUniverseStudio/mini-blind) |
| Lights and sockets | [Ceiling light](https://github.com/StoryUniverseStudio/ceiling-light), [Desk lamp](https://github.com/StoryUniverseStudio/desk-lamp) and [Wall plate](https://github.com/StoryUniverseStudio/wall-plate) |
| Computers | [CRT monitor](https://github.com/StoryUniverseStudio/crt-monitor), [Computer tower](https://github.com/StoryUniverseStudio/computer-tower), [Computer keyboard](https://github.com/StoryUniverseStudio/computer-keyboard), [Computer mouse](https://github.com/StoryUniverseStudio/computer-mouse), [Mouse mat](https://github.com/StoryUniverseStudio/mouse-mat), [Desktop speakers](https://github.com/StoryUniverseStudio/desktop-speakers) and [Printer](https://github.com/StoryUniverseStudio/printer) |
| Electronics | [Laptop](https://github.com/StoryUniverseStudio/laptop), [Power adapter](https://github.com/StoryUniverseStudio/power-adapter), [Webcam](https://github.com/StoryUniverseStudio/webcam), [Flip phone](https://github.com/StoryUniverseStudio/flip-phone), [Music player](https://github.com/StoryUniverseStudio/music-player), [Earphones](https://github.com/StoryUniverseStudio/earphones) and [Alarm clock](https://github.com/StoryUniverseStudio/alarm-clock) |
| Cords | [Power cord](https://github.com/StoryUniverseStudio/power-cord), [Computer cable](https://github.com/StoryUniverseStudio/computer-cable) and [Power strip](https://github.com/StoryUniverseStudio/power-strip) |
| Books and stationery | [Hardback book](https://github.com/StoryUniverseStudio/hardback-book), [Spiral notebook](https://github.com/StoryUniverseStudio/spiral-notebook), [Pencil](https://github.com/StoryUniverseStudio/pencil), [Ballpoint pen](https://github.com/StoryUniverseStudio/ballpoint-pen), [Highlighter](https://github.com/StoryUniverseStudio/highlighter), [Stapler](https://github.com/StoryUniverseStudio/stapler), [Tape dispenser](https://github.com/StoryUniverseStudio/tape-dispenser), [Scissors](https://github.com/StoryUniverseStudio/scissors), [Sticky notes](https://github.com/StoryUniverseStudio/sticky-notes) and [Paper clip](https://github.com/StoryUniverseStudio/paper-clip) |
| Rug and backpacks | [Rug](https://github.com/StoryUniverseStudio/rug) and [Backpack](https://github.com/StoryUniverseStudio/backpack) |
| Drinks and music | [Drink can](https://github.com/StoryUniverseStudio/drink-can) and [CD case](https://github.com/StoryUniverseStudio/cd-case) |
| Other things | [Mug](https://github.com/StoryUniverseStudio/mug), [Wastebasket](https://github.com/StoryUniverseStudio/wastebasket) and [Poster](https://github.com/StoryUniverseStudio/poster) |
| Materials | [Aluminium](https://github.com/StoryUniverseStudio/aluminium), [Book cover](https://github.com/StoryUniverseStudio/book-cover), [Can print](https://github.com/StoryUniverseStudio/can-print), [Ceiling tile](https://github.com/StoryUniverseStudio/ceiling-tile), [Coated fabric](https://github.com/StoryUniverseStudio/coated-fabric), [Cotton fabric](https://github.com/StoryUniverseStudio/cotton-fabric), [Foam rubber](https://github.com/StoryUniverseStudio/foam-rubber), [Frost](https://github.com/StoryUniverseStudio/frost), [Glazed ceramic](https://github.com/StoryUniverseStudio/glazed-ceramic), [Laminate](https://github.com/StoryUniverseStudio/laminate), [LED display](https://github.com/StoryUniverseStudio/led-display), [Light cover](https://github.com/StoryUniverseStudio/light-cover), [Modern paper](https://github.com/StoryUniverseStudio/modern-paper), [Plastic](https://github.com/StoryUniverseStudio/plastic), [Poster art](https://github.com/StoryUniverseStudio/poster-art), [Powder coat](https://github.com/StoryUniverseStudio/powder-coat), [Screen](https://github.com/StoryUniverseStudio/screen), [Sharpened steel](https://github.com/StoryUniverseStudio/steel), [Sticky tape](https://github.com/StoryUniverseStudio/sticky-tape), [Upholstery fabric](https://github.com/StoryUniverseStudio/upholstery-fabric), [Vinyl tile](https://github.com/StoryUniverseStudio/vinyl-tile), [Wall paint](https://github.com/StoryUniverseStudio/wall-paint), [Window glass](https://github.com/StoryUniverseStudio/window-glass), [Varnished oak](https://github.com/StoryUniverseStudio/wood-oak-varnished), [Pine wood](https://github.com/StoryUniverseStudio/wood-pine) and [Zinc-plated steel](https://github.com/StoryUniverseStudio/zinc-plated-steel) |

## Rebuilding it

You only need this if you change the design. The room is described in one file, `Dorm room.json`, which lists its settings, its parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch dorm-room --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "dorm-room/Dorm room.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Dorm room half furnished:Standard"`, or leave out `--make` to build everything.

| Room | What's different | Faces: Hero, Standard, Background |
|---|---|---|
| Dorm room | For two, with cream walls | 15.3 million, 2.6 million, 250,000 |
| Dorm room half furnished | For one, with white walls and a grey floor | 8.0 million, 1.4 million, 150,000 |

The rug's pile adds up to 1.2 million strands.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.4.0/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.10.4:** now lists Bedding 2.1.4, Dorm bed 2.1.3 and Mattress 1.1.1. It looks and works the same as before
- **2.10.3:** now lists Bedding 2.1.3. It looks and works the same as before
- **2.10.2:** the adjustable file is built again with `asset-format` 1.14.1. When the room is used inside another scene, the chairs and desks keep their places for sitting and writing. It looks the same as before
- **2.10.1:** uses the newest Dorm chair and Dorm desk. It looks and works the same as before
- **2.10.0:** added a printer, a pair of speakers, a mouse mat and stationery. Each has its own setting, and 0 leaves it out. To make room, the red notebook is now under the left books, and the keyboard, phone, can, pen and a highlighter have moved a little
- **2.9.2:** at Background, the window, rug and posters now match Hero. Hero and Standard are the same as before
- **2.9.1:** uses the newest Dorm bed. It looks and works the same as before
- **2.9.0:** added **Solid rug**. The room is the same as before until you turn it on
- **2.8.0:** the left backpack is partly open, and the right one lies on its back with its straps loose. Nothing else has changed
- **2.7.0:** added a rug between the beds, a backpack on each side, four drink cans and four CD cases. **Rug** at 0 leaves the rug out. Nothing else has changed
- **2.6.0:** the two ceiling lights now have real tubes and sockets behind a milky cover, and are 20 mm longer. Nothing else has changed
- **2.5.0:** added a microwave on the fridge, plugged into a new wall socket beside it. The mug that was on the fridge is now on the microwave. **Microwave** at 0 leaves it out and puts the mug back. Nothing else has changed
- **2.4.0:** added a clock radio on the left dresser, plugged into a new wall socket behind it. **Clock hour** and **Clock minute** set the time, and **Alarm clock** at 0 leaves it out. Nothing else has changed
- **2.3.0:** added a long mirror on the inside of the door, which swings with it. To leave it out, set the new **Door mirror** setting to 0. Nothing else has changed
- **2.2.0:** the window can now slide open in ready-made versions, and the dial on the fridge can turn. The recipe says that the blind stays as it was made. In the adjustable file, it looks and works the same as before
- **2.1.1:** now lists Mattress 1.0.1 and Bedding 2.1.1. The Blender files are the same
- **2.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Dorm room.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The adjustable room looks and works the same. The old files and scripts are in version 1.3.0
- **1.3.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Every piece of furniture keeps its own settings, which you can change from inside the room. New **Shown** setting, which hides everything. It looks the same as before
- **1.2.0:** added a desktop computer with a CRT monitor, in place of the second laptop, and a power strip. The webcam is plugged in
- **1.1.0:** added door hinges, lamp cords, a laptop charger, two phones, a music player and earphones. The sockets moved into the space under each desk, and there are two of them
- **1.0.0:** first version
