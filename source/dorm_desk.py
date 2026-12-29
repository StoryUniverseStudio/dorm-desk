"""Where every piece of the desk goes. Imported by build.py. Sizes are in metres. The desk stands on Z = 0, and its front faces -Y."""
import json, math, os
import live
from live import Live, choose, derive, frame, least, most, number, when_less, whole
NAME = 'Dorm desk'; START = json.loads(os.environ.get('DESK', '{}'))   # other starting settings, for the ready-made files
def control(name, letter, value, *a, **k): return live.control(name, letter, START.get(name, value), *a, **k)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK, FRONT, DOWN = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
WOODS = ('Light oak', 'Honey oak', 'Brown oak'); WOOD, END = WOODS[0], WOODS[0] + ' end grain'
WIDE = control('Width', 'W', 1.067, .80, 1.60, tip='42 inches is the usual size'); DEEP = control('Depth', 'D', .610, .45, .80); HIGH = control('Height', 'H', .762, .66, .85)
SIDE = control('Drawer side', 'S', 0, 0, 1, 'NONE', '0 puts the drawers on the left, 1 on the right'); COUNT = control('Drawers', 'N', 3, 2, 4, 'NONE', 'The bottom one is deeper'); OPENS = [control(f'Drawer {i + 1} open', f'O{i + 1}', 0., 0., .45, tip='Counted from the top') for i in range(4)]
PENCIL = control('Pencil drawer', 'P', 1, 0, 1, 'NONE', 'The slim one over your knees'); PENCIL_OPEN = control('Pencil drawer open', 'O5', 0., 0., .45); PULLS = control('Pulls', 'G', 0, 0, 1, 'NONE', '0 has grooves for your fingers, 1 has wire pulls')
OAK = control('Wood colour', 'C', 0, 0, 2, 'NONE', '0 light, 1 honey, 2 brown'); TOPCOLOUR = control('Top finish', 'T', 0, 0, 5, 'NONE', '0 light oak, 1 brown oak, 2 maple, 3 white, 4 grey, 5 black'); WEAR = control('Wear', 'A', .35, 0., 1., 'FACTOR', 'Knocks and rubbed edges')
LAMINATES = tuple(c + ' laminate' for c in ('Light oak', 'Brown oak', 'Maple', 'White', 'Grey', 'Black')); EDGES = ('Light oak edging', 'Brown edging', 'Light oak edging', 'Black edging', 'Black edging', 'Black edging'); STEEL, PLASTIC, PULL = 'White powder coat', 'Black textured powder coat', 'Black powder coat'
MATERIALS = {'wood-oak-varnished/Varnished oak': [w + e for w in WOODS for e in ('', ' end grain')], 'laminate/Laminate': [*LAMINATES, *sorted(set(EDGES))], 'powder-coat/Powder coat': [STEEL, PLASTIC, PULL]}
GROUPS = {'sawn-board/Sawn board': ['Sawn board'], 'drawer/Drawer': ['Drawer'], 'drawer-slide/Drawer slide': ['Drawer slide'], 'metal-fastener/Metal fastener': ['Metal fastener'], 'metal-bar/Metal bar': ['Metal bar']}
MOVING = []
TOP, PANEL, FRONTS = .029, .0205, .019          # thicknesses of the top, the side panels and the drawer fronts
FOOT, OVER, EDGE = .006, .010, .003            # the feet, how far the top sticks out, and its plastic edging
STACK = .384                                   # how wide the drawer cabinet is, over its panels
LOW, GAP = .070, .004                          # the bottom of the lowest drawer, and the gaps around the fronts
DEEPER = 1.45                                  # how much taller the bottom drawer is
HAND = derive('HA', SIDE * 2 - 1); OUTER = derive('OX', WIDE / 2 - OVER); FACE = derive('FY', OVER + .002 - DEEP / 2); REAR = derive('RY', DEEP / 2 - OVER - .002)   # the outside of the panels, and their front and back edges
UNDER = derive('UZ', HIGH - TOP); UNIT = derive('UH', (UNDER - LOW) / (COUNT - 1 + DEEPER)); LONG = derive('DL', REAR - FACE - .055)   # one ordinary drawer, and how deep each drawer is
CAB, HOLE = derive('CX', HAND * (OUTER - STACK / 2)), STACK - PANEL * 2                                    # the middle of the cabinet, and the space inside it
INNER = derive('IX', OUTER - STACK + PANEL); KNEE = derive('KW', OUTER + INNER - PANEL * 2); KX = derive('KX', -(HAND * (OUTER - INNER) / 2))   # the space for your knees
FINISH = {'Wood': OAK, 'Top': TOPCOLOUR}


def board(name, length, width, thick, x, y, at, seed, **k):   # `at` is the middle of its near end
    return dict(name=name, group='Sawn board', set=dict(dict(Length_1=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0025, Edge_wear=WEAR * .4, Knocks=WEAR * .5, Point_spacing=2.), **k), mat={'Wood': WOOD, 'End grain': END}, at=frame(x, y, at))
def metal(name, group, x, y, at, seed, mat, **k): return dict(name=name, group=group, set=dict(k, Seed=seed, Edge_wear=WEAR), mat={'Metal': mat}, at=frame(x, y, at))


def drawer(name, x, z, width, high, pull, seed, on, hole, slide, **k):   # a drawer, its slides and its wire pull. `hole` is the space between the panels
    y = FACE + .0008; out = [dict(name=name, group='Drawer', set=dict(dict(Width=width, Height=high, Depth=LONG, Front_thickness=FRONTS, Side_gap=.0135 - GAP / 2, Seed=seed, Edge_wear=WEAR * .5), **k), mat={'Front': WOOD, 'Front end grain': END, 'Box': WOOD, 'Box end grain': END, 'Bottom': WOOD}, at=frame(X, Y, (x, y - pull, z)), show=on)]
    run = LONG - FRONTS - .020; low = z + k.get('Bottom_gap', .012)
    for s, side in ((-1, 'left'), (1, 'right')):
        for part, move in (('Cabinet half', 0), ('Drawer half', pull)): out.append(dict(name=f'{name} {side} slide, {part.split()[0].lower()}', group='Drawer slide', set=dict(Part=part, Left=s < 0, Length=run, Height=slide, Gap=.0133, Seed=seed + s, Edge_wear=WEAR), mat={'Metal': STEEL, 'Roller': STEEL}, at=frame(X, Y, (x + hole / 2 * s, y + FRONTS + .001 - move, low)), show=on))
    out.append(dict(metal(f'{name} pull', 'Metal bar', X, DOWN, (x, y - pull, z + high / 2), seed + 5, PULL, Shape='Bow', Length=.096, Height=.030, Corner_radius=.010, Bar_width=.008, Section='Round', Unevenness=0., Hammer_marks=0., Pitting=0.), show=PULLS if on == 1 else on * PULLS)); return out


def pieces():
    # the top: a laminated board with plastic edging all round
    mid = UNDER + TOP / 2; edge = {'Wood': EDGES[0], 'End grain': EDGES[0]}; strip = dict(Edge_radius=.0012, Edge_wear=WEAR * .5, Knocks=WEAR * .3, Point_spacing=1.5)
    out = [dict(board('top', WIDE - EDGE * 2, DEEP - EDGE * 2, TOP, X, Y, (EDGE - WIDE / 2, 0, mid), 1, Edge_radius=.0003, Edge_wear=WEAR * .3, Knocks=0., Point_spacing=5.), mat={'Wood': LAMINATES[0], 'End grain': LAMINATES[0]})]
    for s, n in ((-1, 'front'), (1, 'back')): out.append(dict(board(f'top {n} edging', WIDE, TOP, EDGE, X, Z, (-WIDE / 2, (DEEP / 2 - EDGE / 2) * s, mid), 2 + s, **strip), mat=edge))
    for s, n in ((-1, 'left'), (1, 'right')): out.append(dict(board(f'top {n} edging', DEEP - EDGE * 2, TOP, EDGE, Y, Z, ((WIDE / 2 - EDGE / 2) * s, EDGE - DEEP / 2, mid), 5 + s, **strip), mat=edge))
    # three upright panels, standing on plastic feet
    tall, wide = UNDER - FOOT, REAR - FACE; panels = (('drawer side panel', HAND * (OUTER - PANEL / 2), 11), ('middle panel', HAND * (INNER - PANEL / 2), 12), ('knee side panel', -(HAND * (OUTER - PANEL / 2)), 13))
    for n, x, seed in panels:
        out.append(board(n, tall, wide, PANEL, Z, Y, (x, 0, FOOT), seed, Strips=7, Point_spacing=3.5))
        for s, e in ((-1, 'front'), (1, 'back')): out.append(metal(f'{n} {e} foot', 'Metal fastener', X, FRONT, (x, (REAR - .035) * s, FOOT), 3, PLASTIC, Length=.012, Shaft_width=.004, Shaft_shape='Round', Taper=0., End_1='Domed', Size_1=.019, Height_1=FOOT, End_2='None', Unevenness=0., Hammer_marks=0., Pitting=0.))
    # the cabinet's back, floor and kick board, and the panel behind your knees
    out.append(board('cabinet back', HOLE, UNDER - FOOT - .02, .008, X, Z, (CAB - HOLE / 2, REAR - .006, (UNDER + FOOT + .02) / 2), 21, Edge_radius=.0006, Strips=4, Point_spacing=5.)); out.append(board('cabinet floor', HOLE, wide - .070, .010, X, Y, (CAB - HOLE / 2, .020, LOW - .009), 22, Edge_radius=.0008, Strips=4, Point_spacing=5.))
    out.append(board('kick board', HOLE, LOW - FOOT - .016, .019, X, Z, (CAB - HOLE / 2, FACE + .060, (LOW + FOOT - .016) / 2 + .001), 23)); out.append(board('knee panel', KNEE, .300, PANEL, X, Z, (KX - KNEE / 2, REAR - .040, UNDER - .100 - .150), 24, Strips=3, Point_spacing=3.))
    # the drawers
    for i in range(4):
        last = COUNT - 1; high = choose(i, last, UNIT, UNIT * DEEPER) - GAP; z = choose(i, last, UNDER - UNIT * (i + 1), LOW); on = choose(i, COUNT, 1, 0) if i > 1 else 1; out += drawer(f'drawer {i + 1}', CAB, z, HOLE - GAP, high, least(OPENS[i], LONG - .10), 31 + 10 * i, on, HOLE, .036, Finger_bevel=(1 - PULLS) * .012)
    out += drawer('pencil drawer', KX, UNDER - .078, KNEE - GAP, .074, least(PENCIL_OPEN, LONG - .10), 81, PENCIL, KNEE, .030, Finger_bevel=0., Bottom_gap=.007, Top_gap=.012, Box_thickness=.010)
    return [dict(p, then=[('Desk finish', FINISH)]) for p in out]


def own_groups(got, mats):
    import finish; return [finish.build('Desk finish', mats, [('Wood', WOODS), ('Wood', [w + ' end grain' for w in WOODS]), ('Top', LAMINATES), ('Top', EDGES)])]
