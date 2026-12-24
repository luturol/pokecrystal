"""Phase 1.11.1: Johto's maps as a walkable graph, read from the source.

Used by johto.py to find which trainers cannot be avoided, and how many steps
are taken in grass or caves. Standard library only.

Simplifications: trainers that spin are taken to look in all four directions
(a careful player can slip past some of them); ice is walked, not slid on;
blocks changed by scripts are drawn as in the map file, except OPENED.
"""
import heapq, os, re
from collections import deque

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def read(p): return open(os.path.join(ROOT, p)).read()


DIRS = {'UP': (0, -1), 'DOWN': (0, 1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
COLL = {m[0]: int(m[1], 16) for m in re.findall(r'DEF COLL_(\w+)\s+EQU \$(\w+)', read('constants/collision_constants.asm'))}
PERM = [x for x in re.findall(r'^\s*db (LAND|WATER|WALL)_TILE', read('data/collision/collision_permissions.asm'), re.M)]
CUT_TREE, TALL, LONG = COLL['CUT_TREE'], COLL['TALL_GRASS'], COLL['LONG_GRASS']
HOPS = {0xa0: ('RIGHT',), 0xa1: ('LEFT',), 0xa3: ('DOWN',), 0xa4: ('DOWN', 'RIGHT'), 0xa5: ('DOWN', 'LEFT')}
# side walls: the directions that cannot be walked out of the cell (the opposite cannot be walked into it)
WALLS = {0xb0: ('RIGHT',), 0xb1: ('LEFT',), 0xb2: ('UP',), 0xb3: ('DOWN',), 0xb4: ('DOWN', 'RIGHT'), 0xb5: ('DOWN', 'LEFT'),
         0xb6: ('UP', 'RIGHT'), 0xb7: ('UP', 'LEFT')}
OPP = {'UP': 'DOWN', 'DOWN': 'UP', 'LEFT': 'RIGHT', 'RIGHT': 'LEFT'}

SIZE = {m[0]: (int(m[1]), int(m[2])) for m in re.findall(r'map_const (\w+),\s*(\d+),\s*(\d+)', read('constants/map_constants.asm'))}
def key(s): return re.sub(r'[^A-Z0-9]', '', s.upper())
ATTR = re.findall(r'^\s*(map_attributes|connection) (.*)$', read('data/maps/attributes.asm'), re.M)
NAME, CONN, cur = {}, {}, None
for kind, args in ATTR:
    a = [x.strip() for x in args.split(',')]
    if kind == 'map_attributes': cur = a[1]; NAME[cur] = a[0]; CONN[cur] = []
    elif cur: CONN[cur].append((a[0].upper(), a[2], int(a[3])))
CONST = {v: k for k, v in NAME.items()}
INFO = {m[0]: (m[1], m[2]) for m in re.findall(r'^\s*map (\w+), (TILESET_\w+), (\w+),', read('data/maps/maps.asm'), re.M)}


def label_file(src, label, kind):
    """The INCBIN/INCLUDE that follows a label (labels may be stacked)."""
    m = re.search(rf'^{label}:+[^\n]*\n(?:\w+:+[^\n]*\n)*\s*{kind} "([^"]+)"', src, re.M)
    return m.group(1) if m else None


BLOCKS, TSETS = read('data/maps/blocks.asm'), read('gfx/tilesets.asm')
TNAMES = re.findall(r'^\s*tileset (\w+)', read('data/tilesets.asm'), re.M)
TIDS = ['TILESET_0'] + re.findall(r'^\s*const (TILESET_\w+)', read('constants/tileset_constants.asm'), re.M)
_coll = {}


def tile_colls(tid):
    name = TNAMES[TIDS.index(tid)]
    if name not in _coll:
        rows = re.findall(r'^\s*tilecoll (\w+), (\w+), (\w+), (\w+)', read(label_file(TSETS, name + 'Coll', 'INCLUDE')), re.M)
        _coll[name] = [[COLL[x] if x in COLL else int(x, 16) for x in r] for r in rows]
    return _coll[name]


# Floor that a script opens on the way: the boulders pushed down in Blackthorn Gym.
OPENED = {'BLACKTHORN_GYM_1F': [(8, 2), (2, 4), (8, 6)]}


class Map:
    def __init__(self, const):
        self.const, self.name = const, NAME[const]
        w, h = SIZE[const]; self.w, self.h = 2 * w, 2 * h
        tid, self.env = INFO[self.name]
        blk = open(os.path.join(ROOT, label_file(BLOCKS, self.name + '_Blocks', 'INCBIN')), 'rb').read()
        tc = tile_colls(tid)
        self.c = [[(tc[blk[(y // 2) * w + x // 2]] if blk[(y // 2) * w + x // 2] < len(tc) else [7] * 4)[(y % 2) * 2 + x % 2]
                   for x in range(self.w)] for y in range(self.h)]
        for bx, by in OPENED.get(const, ()):
            for x in (bx, bx + 1):
                for y in (by, by + 1): self.c[y][x] = 0
        t = self.src = read(f'maps/{self.name}.asm')
        self.warps = [(int(a), int(b), c, int(d)) for a, b, c, d in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+), (\w+), (-?\d+)', t, re.M)]
        labels = {m[0]: (m[1], m[2]) for m in re.findall(r'^(\w+):\n(?:.*\n)??\s*trainer (\w+), (\w+),', t, re.M)}
        self.trainers, self.pois, self.objects = [], [], {}
        for l in re.findall(r'^\s*object_event\s+(.*)$', t, re.M):
            a = [x.strip() for x in l.split(',')]
            x, y, spr, mv, typ, rng, scr = int(a[0]), int(a[1]), a[2], a[3], a[9], a[10], a[11].split(';')[0].strip()
            self.objects[scr] = (x, y)
            if typ == 'OBJECTTYPE_TRAINER' and scr in labels:
                d = mv.split('_')[-1]
                self.trainers.append(dict(id=labels[scr], x=x, y=y, range=int(rng), dirs=[d] if d in DIRS else list(DIRS), script=scr))
            elif typ == 'OBJECTTYPE_ITEMBALL': self.pois.append((x, y))
        self.sight = {}
        for i, tr in enumerate(self.trainers):
            for d in tr['dirs']:
                for n in range(1, tr['range'] + 1):
                    p = (tr['x'] + DIRS[d][0] * n, tr['y'] + DIRS[d][1] * n)
                    if 0 <= p[0] < self.w and 0 <= p[1] < self.h: self.sight.setdefault(p, set()).add(i)
        self.solid = {(tr['x'], tr['y']) for tr in self.trainers}

    def kind(self, x, y): return self.c[y][x]

    def moves(self, x, y, water, cut):
        """Cells reached with one step inside this map."""
        here = self.c[y][x]
        for d, (dx, dy) in DIRS.items():
            nx, ny = x + dx, y + dy
            if d in WALLS.get(here, ()): continue
            if not (0 <= nx < self.w and 0 <= ny < self.h): yield d, None; continue
            t = self.c[ny][nx]
            if here in HOPS and d in HOPS[here]:  # jump over the next cell
                nx, ny = nx + dx, ny + dy
                if 0 <= nx < self.w and 0 <= ny < self.h: yield d, (nx, ny)
                continue
            if OPP[d] in WALLS.get(t, ()): continue
            if self.passable(nx, ny, water, cut): yield d, (nx, ny)

    def passable(self, x, y, water, cut):
        t = self.c[y][x]
        if (x, y) in self.solid: return False
        if t == CUT_TREE: return cut
        p = PERM[t] if t < len(PERM) else 'WALL'
        return p == 'LAND' or (p == 'WATER' and water)

    def wild_kind(self, x, y):
        """'grass' where land encounters happen, 'water' on water, else None."""
        t = self.c[y][x]
        if t < len(PERM) and PERM[t] == 'WATER': return 'water'
        if t in (TALL, LONG) or self.env in ('CAVE', 'DUNGEON'): return 'grass'
        return None


_maps = {}
def get(const):
    if const not in _maps: _maps[const] = Map(const)
    return _maps[const]


def step(node, water, cut, blocked=frozenset()):
    """Neighbours of (map, x, y), through warps and connections too."""
    mc, x, y = node; m = get(mc)
    for wx, wy, dst, n in m.warps:
        if (wx, wy) == (x, y) and n > 0 and dst in NAME:
            t = get(dst).warps
            if n <= len(t): yield (dst, t[n - 1][0], t[n - 1][1])
    for d, p in m.moves(x, y, water, cut):
        if p: q = (mc, *p)
        else:
            q = None
            for cd, dst, off in CONN[mc]:
                if (cd, d) in (('NORTH', 'UP'), ('SOUTH', 'DOWN'), ('WEST', 'LEFT'), ('EAST', 'RIGHT')):
                    o = get(dst); nx, ny = (x - 2 * off, o.h - 1 if d == 'UP' else 0) if d in ('UP', 'DOWN') else (o.w - 1 if d == 'LEFT' else 0, y - 2 * off)
                    if 0 <= nx < o.w and 0 <= ny < o.h and o.passable(nx, ny, water, cut): q = (dst, nx, ny)
        if q and q not in blocked: yield q


def path(start, goals, done=(), water=False, cut=False, blocked=frozenset(), penalty=2000):
    """Cheapest walk that meets as few new trainers as possible, or None."""
    goals = set(goals); dist = {start: 0}; prev = {}; q = [(0, start)]
    while q:
        c, n = heapq.heappop(q)
        if c > dist[n]: continue
        if n in goals:
            out = [n]
            while n in prev: n = prev[n]; out.append(n)
            return out[::-1]
        seen = get(n[0]).sight.get(n[1:], set())
        for k in step(n, water, cut, blocked):
            s = get(k[0]).sight.get(k[1:], set())
            new = s if k[0] != n[0] else s - seen
            cc = c + 1 + penalty * sum((k[0], i) not in done for i in new)
            if cc < dist.get(k, 1 << 30): dist[k] = cc; prev[k] = n; heapq.heappush(q, (cc, k))
    return None


def beside(mc, x, y): return [(mc, x + dx, y + dy) for dx, dy in DIRS.values()] + [(mc, x + 2 * dx, y + 2 * dy) for dx, dy in DIRS.values()]


def tour(mc, water, cut):
    """Steps of a walk to every item and trainer of one map (nearest first)."""
    m = get(mc); left = set(m.pois) | {(t['x'], t['y']) for t in m.trainers}
    starts = [(x, y) for x, y, _, _ in m.warps] + [(x, y) for x in range(m.w) for y in (0, m.h - 1) if m.passable(x, y, water, cut)] \
        + [(x, y) for y in range(m.h) for x in (0, m.w - 1) if m.passable(x, y, water, cut)]
    out, pos = [], starts[0] if starts else None
    def bfs(a, goal):
        prev = {a: None}; q = deque([a])
        while q:
            n = q.popleft()
            if goal(n):
                r = []
                while n is not None: r.append(n); n = prev[n]
                return r[::-1]
            for _, p in m.moves(*n, water, cut):
                if p and p not in prev: prev[p] = n; q.append(p)
        return None
    while pos and True:
        near = lambda n: any((n[0] + dx, n[1] + dy) in left for dx, dy in DIRS.values()) or n in left
        r = bfs(pos, near)
        if r is None:  # another part of the map: enter it from its own door
            r = next((p for p in (bfs(s, near) for s in starts) if p), None) if left else None
            if r is None: break
        out += r[1:]; pos = r[-1]
        left -= {pos} | {(pos[0] + dx, pos[1] + dy) for dx, dy in DIRS.values()}
    if pos and starts:  # and out by the farthest exit
        far = max(starts, key=lambda s: abs(s[0] - starts[0][0]) + abs(s[1] - starts[0][1]))
        r = bfs(pos, lambda n: n == far)
        if r: out += r[1:]
    return [(mc, *p) for p in out]
