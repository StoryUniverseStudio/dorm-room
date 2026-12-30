"""Where everything in the dorm room goes. Imported by build.py. Sizes are in metres. The middle of the floor is at 0, 0, 0. The window is at +Y and the door is at -Y."""
import json, math, os
import live
from live import Live, choose, derive, frame, number
NAME = 'Dorm room'; START = json.loads(os.environ.get('ROOM', '{}'))   # other starting settings, for the ready-made files
def control(name, letter, value, *a, **k): return live.control(name, letter, START.get(name, value), *a, **k)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK, FRONT = (-1, 0, 0), (0, -1, 0)
W = control('Width', 'W', 3.66, 3.5, 8., tip='From side wall to side wall'); D = control('Length', 'D', 5.18, 5.1, 12., tip='From the door to the window'); H = control('Height', 'H', 2.44, 2.30, 4.)
OPEN = control('Door open', 'A', 0., 0., math.pi * 100 / 180, 'ANGLE'); SLID = control('Window open', 'S', 0., 0., 1., 'FACTOR'); DROP = control('Blind lowered', 'L', 1., 0., 1., 'FACTOR'); TILT = control('Blind tilt', 'T', .35, -1.35, 1.35, 'ANGLE')
BOTH = control('People', 'N', 2, 1, 2, 'NONE', 'Furniture on one side of the room, or both'); PAINT = control('Wall colour', 'C', 0, 0, 3, 'NONE', '0 cream, 1 white, 2 pale blue, 3 pale yellow'); TILES = control('Floor colour', 'F', 0, 0, 2, 'NONE', '0 beige, 1 grey, 2 white')
WALLS = tuple(f'{c} painted block' for c in ('Cream', 'White', 'Pale blue', 'Pale yellow')); FLOORS = tuple(f'{c} vinyl tile' for c in ('Beige', 'Grey', 'White'))
GROUPS = {f'{r}/{n}': [n] for r, n in (('block-wall', 'Block wall'), ('tile-floor', 'Tile floor'), ('suspended-ceiling', 'Suspended ceiling'), ('cove-base', 'Cove base'), ('wall-plate', 'Wall plate'), ('door-frame', 'Door frame'), ('flush-door', 'Flush door'), ('lever-handle', 'Lever handle'), ('sliding-window', 'Sliding window'), ('mini-blind', 'Mini blind'), ('ceiling-light', 'Ceiling light'), ('desk-lamp', 'Desk lamp'), ('laptop', 'Laptop'), ('webcam', 'Webcam'), ('hardback-book', 'Hardback book'), ('spiral-notebook', 'Spiral notebook'), ('pencil', 'Pencil'), ('ballpoint-pen', 'Ballpoint pen'), ('highlighter', 'Highlighter'), ('mug', 'Mug'), ('wastebasket', 'Wastebasket'), ('poster', 'Poster'), ('mattress', 'Mattress'))}
BOOKS = [f'{c} book cover' for c in ('Blue', 'Red', 'Green', 'Orange', 'Grey', 'Plain black', 'Plain navy', 'Plain maroon')]; POSTERS = ['Sunset poster', 'Rings poster', 'Hills poster', 'Blocks poster']
MATERIALS = {'wall-paint/Wall paint': list(WALLS), 'vinyl-tile/Vinyl tile': [*FLOORS, 'Black vinyl tile'], 'ceiling-tile/Ceiling tile': ['Fissured ceiling tile'], 'plastic/Plastic': ['White plastic', 'White textured plastic', 'Grey plastic', 'Black plastic', 'Black textured plastic', 'Black soft plastic', 'Silver plastic', 'Red plastic', 'Blue plastic', 'Yellow plastic', 'Bright yellow plastic', 'Bright pink plastic', 'Pink rubber'], 'powder-coat/Powder coat': ['White powder coat', 'Silver powder coat', 'Brown powder coat', 'Black powder coat'], 'modern-paper/Modern paper': ['White paper', 'Page edges', 'White card', 'Red card', 'Green card', 'Yellow card'], 'book-cover/Book cover': BOOKS, 'light-cover/Light cover': ['Lit light cover', 'Lit warm bulb', 'Unlit warm bulb'], 'screen/Screen': ['Blue screen on', 'Screen off'], 'glazed-ceramic/Glazed ceramic': ['White glazed ceramic', 'Navy glazed ceramic', 'Red glazed ceramic', 'Unglazed ceramic'], 'zinc-plated-steel/Zinc-plated steel': ['Zinc-plated steel'], 'window-glass/Window glass': ['Clear window glass'], 'wood-pine/Pine wood': ['Pine'], 'laminate/Laminate': ['Light oak laminate', 'Light oak edging'], 'poster-art/Poster art': POSTERS, 'sticky-tape/Sticky tape': ['Clear tape', 'Masking tape']}
MATERIALS['coated-fabric/Coated fabric'] = ['Blue coated nylon']; OUTLINES = {}; T = .0925; HOLE = .472; WIN = 1.46; SILL = .914; TALL = 1.22; ZN = 'Zinc-plated steel'
NORTH = derive('YN', D / 2); EAST = derive('XE', W / 2)
walls = [('Wall colours', {'Wall colour': PAINT, 'Floor colour': TILES})]
MOVING = [('door', frame(BACK, FRONT, (.457, -NORTH + .014, .008)), 'rotation_euler', 2, math.pi - OPEN)]
# the furniture is lined up along the side walls, from the window towards the door. Every number is the middle of one item, measured from the window
BED, DESK, DRESSER, ROBE = 1.115, 2.768, 3.713, 4.582
SIDES = {'left': (Y, BACK, -1), 'right': (FRONT, X, 1)}


def spot(side, along, off, high, dx=0., dy=0.):   # a place beside a wall. `off` is how far from it, dx is along the wall and dy is towards it
    x, y, s = SIDES[side]; return ((EAST - off + dy) * s, NORTH - along + dx * x[1], high)
def turned(side, a):   # the directions of something that faces the room, turned by an angle
    x, y, _ = SIDES[side]; c, s = math.cos(a), math.sin(a); return tuple(x[i] * c + y[i] * s for i in range(3)), tuple(y[i] * c - x[i] * s for i in range(3))
def stand(tilt, way):   # for something long that leans in a pot
    up = (math.sin(tilt) * math.cos(way), math.sin(tilt) * math.sin(way), math.cos(tilt)); side = (-math.sin(way), math.cos(way), 0); return up, side


def pieces():
    out = []; add = lambda name, group, at, mat, show=None, then=(), on=None, **k: out.append(dict(name=name, group=group, set={a.replace('_', ' '): b for a, b in k.items()}, mat=mat, at=at, **(dict(show=show) if show is not None else {}), then=then, **(dict(on=on) if on else {})))
    # the room itself
    wall = dict(Block=WALLS[0], Mortar=WALLS[0]); high = H + .05
    add('window wall', 'Block wall', frame(X, Y, (-EAST - T, NORTH, 0)), wall, then=walls, Length=W + 2 * T, Height=high, Opening=True, Opening_start=EAST + T - WIN / 2 - .002, Opening_width=WIN + .004, Opening_bottom=SILL - .002, Opening_height=TALL + .004, Seed=1)
    add('door wall', 'Block wall', frame(BACK, FRONT, (EAST + T, -NORTH, 0)), wall, then=walls, Length=W + 2 * T, Height=high, Opening=True, Opening_start=EAST + T - HOLE - .001, Opening_width=HOLE * 2 + .002, Opening_bottom=-.05, Opening_height=2.212, Seed=2)
    add('left wall', 'Block wall', frame(Y, BACK, (-EAST, -NORTH, 0)), wall, then=walls, Length=D, Height=high, Seed=3); add('right wall', 'Block wall', frame(FRONT, X, (EAST, NORTH, 0)), wall, then=walls, Length=D, Height=high, Seed=4)
    add('floor', 'Tile floor', frame(X, Y, (-EAST - T, -NORTH - T, 0)), dict(Tile=FLOORS[0], Base='Black vinyl tile', **{'Second tile': FLOORS[0]}), then=walls, Length=W + 2 * T, Width=D + 2 * T); add('ceiling', 'Suspended ceiling', frame(X, Y, (-EAST, -NORTH, H)), dict(Panel='Fissured ceiling tile', Rail='White powder coat'), Length=W, Width=D)
    rubber = dict(Rubber='Black soft plastic'); add('base at the window', 'Cove base', frame(X, Y, (-EAST, NORTH, 0)), rubber, Length=W, Seed=1); add('base on the left', 'Cove base', frame(Y, BACK, (-EAST, -NORTH + .003, 0)), rubber, Length=D - .006, Seed=2); add('base on the right', 'Cove base', frame(FRONT, X, (EAST, NORTH - .003, 0)), rubber, Length=D - .006, Seed=3)
    for n, x in (('one', EAST), ('other', -.5135)): add(f'base on {n} side of the door', 'Cove base', frame(BACK, FRONT, (x, -NORTH, 0)), rubber, Length=EAST - .5135, Seed=4)
    # the window and its blind, the door and the lights
    add('window', 'Sliding window', frame(X, Y, (0, NORTH + .0165, SILL)), dict(Frame='Silver powder coat', Glass='Clear window glass', Seal='Black soft plastic', Latch='Black plastic'), Width=WIN, Height=TALL, Open=SLID); add('blind', 'Mini blind', frame(X, Y, (0, NORTH - .018, 2.20)), dict(Slats='White powder coat', Rails='White powder coat', Cords='White plastic'), Width=1.56, Height=1.31, Lowered=DROP, Tilt=TILT)
    add('door frame', 'Door frame', frame(BACK, FRONT, (0, -NORTH, 0)), dict(Paint='Brown powder coat'), Wall_thickness=T); base = (.457, -NORTH + .014, .008); on = lambda x, y, z: (base[0] + x, base[1] + y, base[2] + z)
    add('door panel', 'Flush door', frame(X, Y, on(0., 0., 0.)), dict(Face='Light oak laminate', Edge='Light oak edging', Plate=ZN), on='door'); lock = dict(Metal=ZN, Keyhole='Black plastic'); add('inside handle', 'Lever handle', frame(X, Y, on(.844, 0., 1.)), lock, on='door', Thumb_turn=True, Right=True); add('outside handle', 'Lever handle', frame(BACK, FRONT, on(.844, .0445, 1.)), lock, on='door')
    for i, y in enumerate((-1.2192, 1.2192)): add(f'light {i + 1}', 'Ceiling light', frame(Y, BACK, (0, y, H - .0005)), dict(Body='White powder coat', Cover='Lit light cover', Ends='White plastic'), Seed=i + 1)
    plate = dict(Plate='White plastic', Inside='White plastic', Slots='Black plastic', Screw='White plastic'); add('light switch', 'Wall plate', frame(BACK, FRONT, (-.66, -NORTH, 1.2)), plate, Type='Switch', On=True)
    # what is on each side
    for side, show in (('left', None), ('right', Live(number(BOTH) - 1, '(N-1)'))):
        left = side == 'left'; x, y, s = SIDES[side]; mine = dict(show=show) if show is not None else {}; put = lambda name, path, at: out.append(dict(name=f'{side} {name}', file=path, at=at, **mine))
        put('bed', 'dorm-bed/Dorm bed', frame(x, y, spot(side, BED, .665, 0))); up = (Y, BACK); add(f'{side} mattress', 'Mattress', frame(*up, spot(side, BED, .665, .4210)), {k: 'Blue coated nylon' for k in ('Top cover', 'Side cover', 'Piping', 'Vent')}, **mine, Length=2.016, Width=.898, Height=.172, Seed=1 + left); put('bedding', 'bedding/Bedding' if left else 'bedding/Bedding untidy', frame(*up, spot(side, BED, .665, .4215)))
        put('desk', 'dorm-desk/Dorm desk', frame(x, y, spot(side, DESK, .325, 0))); a = .22 if left else -.55; put('chair', 'dorm-chair/Dorm chair', frame(*[tuple(-v for v in d) for d in turned(side, a)], spot(side, DESK, .80 if left else .95, 0, .15)))
        put('dresser', 'dorm-dresser/Dorm dresser', frame(x, y, spot(side, DRESSER, .274, 0))); put('wardrobe', 'dorm-wardrobe/Dorm wardrobe', frame(x, y, spot(side, ROBE, .325, 0)))
        here = lambda name, group, along, a, dx, dy, z, mat, off=.325, **k: add(f'{side} {name}', group, frame(*turned(side, a), spot(side, along, off, z, dx, dy)), mat, **mine, **k); top = .7622; book = lambda c: {'Cover': c + ' book cover', 'Pages': 'Page edges', 'Spine label': 'White card'}
        here('sockets', 'Wall plate', DESK, 0., -.40, 0., .40, plate, off=0.)
        here('lamp', 'Desk lamp', DESK, .7 if left else -.6, .40 if left else -.40, .17, top, dict(Paint='Black powder coat', Neck=ZN, Inside='White powder coat', Bulb='Lit warm bulb' if left else 'Unlit warm bulb', Switch='Black plastic')); case = dict(Case='Black textured plastic', Deck='Silver plastic', Keys='Black textured plastic', Lid='Silver plastic', Metal=ZN)
        if left:
            here('laptop', 'Laptop', DESK, .08, -.06, -.02, top, dict(case, Screen='Blue screen on')); here('webcam', 'Webcam', DESK, -.25, .185, .10, top, {'Body': 'White plastic', 'Ring': 'Grey plastic', 'Lens': 'Black plastic', 'Stand': 'Black plastic', 'Cable colour': 'Black soft plastic'}, Cable=.10); here('mug', 'Mug', DESK, .9, .235, -.12, top, dict(Glaze='Navy glazed ceramic', Foot='Unglazed ceramic', Drink='Black plastic')); stack = ((-.415, .0, .1, .254, .203, .040, 'Blue'), (-.41, .01, .24, .235, .180, .030, 'Grey'), (-.42, .0, -.05, .210, .140, .024, 'Orange')); z = top
            here('notebook', 'Spiral notebook', DRESSER, .3, -.18, -.02, top, dict(Cover='Red card', Pages='White paper', Wire=ZN), off=.274); here('highlighter', 'Highlighter', DESK, .5, .30, -.22, top, {'Body': 'Bright yellow plastic', 'Cap colour': 'Bright yellow plastic', 'Tip': 'Bright yellow plastic'}); here('pen', 'Ballpoint pen', DRESSER, 1.1, -.17, .0, top + .0125, dict(Barrel='White plastic', Colour='Blue plastic', Metal=ZN), off=.274)
        else:
            here('laptop', 'Laptop', DESK, -.12, .22, .06, top, dict(case, Screen='Screen off'), Open=0.); here('notebook', 'Spiral notebook', DESK, -.2, -.105, -.10, top, dict(Cover='Green card', Pages='White paper', Wire=ZN), Thickness=.012); here('pencil', 'Pencil', DESK, .7, -.09, -.10, top + .0153, dict(Paint='Yellow plastic', Wood='Pine', Lead='Black plastic', Metal=ZN, Rubber='Pink rubber'), Length=.155, Sharp=.6, Rubber_left=.5); here('mug', 'Mug', DRESSER, 2.2, .22, .04, top, dict(Glaze='Red glazed ceramic', Foot='Unglazed ceramic', Drink='Black plastic'), off=.274); stack = ((-.20, .02, -.1, .254, .203, .045, 'Green'), (-.19, .02, .1, .240, .190, .032, 'Red'), (-.20, .03, -.3, .280, .216, .014, 'Plain black')); z = top
            here('highlighter', 'Highlighter', DESK, -.5, .10, -.21, top, {'Body': 'Bright pink plastic', 'Cap colour': 'Bright pink plastic', 'Tip': 'Bright pink plastic'})
        for i, (dx, dy, a, h_, w_, t_, c) in enumerate(stack): here(f'book {i + 1}', 'Hardback book', DESK if left else DRESSER, a + math.pi / 2, dx, dy, z, book(c), off=.325 if left else .274, Height=h_, Width=w_, Thickness=t_, Seed=i + 1 + 5 * left, Round_back=0. if t_ < .02 else .5); z += t_ + .0004
        potx, poty = (-.26, .235) if left else (-.17, .20); here('pen pot', 'Mug', DESK, 0., potx, poty, top, dict(Glaze='White glazed ceramic', Foot='Unglazed ceramic', Drink='Black plastic'), Handle_size=0., Height=.10, Width=.078, Wall=.0025); px, py, _ = spot(side, DESK, .325, 0, potx, poty)
        for i, (group, long, way) in enumerate((('Pencil', .175, .4), ('Ballpoint pen', .149, 2.4), ('Pencil', .150, 4.3))):
            tilt = .13; up, across = stand(tilt, way); r = long / 2; low = .0155; mat = dict(Paint='Yellow plastic', Wood='Pine', Lead='Black plastic', Metal=ZN, Rubber='Pink rubber') if group == 'Pencil' else dict(Barrel='White plastic', Colour='Red plastic' if left else 'Blue plastic', Metal=ZN); lift = {} if group == 'Pencil' else dict(Cap='On')
            add(f'{side} pot {group.lower()} {i + 1}', group, frame(up, across, (px + low * math.cos(way) + up[0] * r, py + low * math.sin(way) + up[1] * r, top + (.0105 if group == 'Pencil' else .016) + up[2] * (long / 2 + .003))), mat, **mine, **lift, Length=long)
        here('bin', 'Wastebasket', DESK, .0, .20, .165, 0, dict(Plastic='Black textured plastic' if left else 'Grey plastic'), **({} if left else dict(Squareness=0., Depth=.27)))
        shown = ((BED, .10, 1.62, .61, .914, 0), (DRESSER, .0, 1.55, .50, .75, 1)) if left else ((BED, -.05, 1.60, .61, .914, 2), (DRESSER, .02, 1.50, .55, .55, 3))
        for i, (along, dx, z_, w_, h_, art) in enumerate(shown): roll = .012 if i else -.008; add(f'{side} poster {i + 1}', 'Poster', frame(tuple(v * math.cos(roll) + (math.sin(roll) if k == 2 else 0.) for k, v in enumerate(x)), y, spot(side, along, .0012, z_, dx)), {'Picture': POSTERS[art], 'Back': 'White paper', 'Tape strip': 'Clear tape' if i else 'Masking tape'}, **mine, Width=w_, Height=h_, Seed=i + 2 * left)
    out.append(dict(name='mini fridge', file='mini-fridge/Mini fridge', at=frame(X, Y, (-.18, NORTH - .335, 0)))); add('fridge mug', 'Mug', frame(X, Y, (-.10, NORTH - .33, .6462)), dict(Glaze='White glazed ceramic', Foot='Unglazed ceramic', Drink='Black plastic'))
    return out


def own_groups(got, mats):
    import finish; return [finish.build('Wall colours', mats, [('Wall colour', WALLS), ('Floor colour', FLOORS)])]
