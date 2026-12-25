#!/usr/bin/env python3
"""Phases 1.8.1 and 1.11.13: rebalance the regular trainers of Kanto's routes.

    python3 tools/kanto_trainers/rebalance.py          # rewrite their parties
    python3 tools/kanto_trainers/rebalance.py --check  # only print the plan

Rewrites, in data/trainers/parties.asm, the parties of the trainers placed on
the Kanto routes listed in ROUTES (gyms, the rival, Red, the Elite Four and
the areas reached before the Elite Four are left alone), and writes the
before/after audit to docs/KANTO_TRAINERS.md. Everything is derived from the
game's own data (learnsets, evolutions, TM/HM compatibility, moves, base
experience), so every species, move and item is legal in Generation II.
The "before" parties are read from git at BASE_REV, the commit this phase
started from, so running the script again gives the same result.
"""
import hashlib, os, re, subprocess, sys
from collections import OrderedDict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PARTIES = os.path.join(ROOT, 'data', 'trainers', 'parties.asm')
AUDIT = os.path.join(ROOT, 'docs', 'KANTO_TRAINERS.md')
BASE_REV = '8a248b202'  # last commit before Phase 1.8.1

# map -> (tier, level of the first trainer's ace, level of the last trainer's ace)
# Tiers follow the order Kanto opens up after the Elite Four: the S.S. Aqua
# lands in Vermilion; the north and east are open at once; the south needs a
# long walk or the Cycling Road; the sea routes need Surf, and the west
# (Routes 1-3) is reached last, through Pallet Town or Diglett's Cave.
ROUTES = OrderedDict([
    ('Route6',      ('early', 66, 67)), ('Route11', ('early', 66, 68)),
    ('Route24',     ('early', 68, 68)), ('Route25', ('early', 67, 69)),
    ('Route9',      ('early', 68, 69)), ('Route10South', ('early', 68, 69)),
    ('Route4',      ('early', 69, 70)), ('Route8', ('early', 69, 70)),
    ('Route12',     ('intermediate', 74, 76)), ('Route13', ('intermediate', 75, 76)),
    ('Route14',     ('intermediate', 75, 77)), ('Route15', ('intermediate', 76, 77)),
    ('Route18',     ('intermediate', 76, 77)), ('Route17', ('intermediate', 77, 78)),
    ('Route19',     ('advanced', 80, 81)), ('Route20', ('advanced', 80, 82)),
    ('Route21',     ('advanced', 81, 82)), ('Route1', ('advanced', 82, 83)),
    ('Route2',      ('advanced', 82, 84)), ('Route3', ('advanced', 83, 84)),
])
# Phase 1.11.13.1: the parties have the sizes of Phase 1.8.1 again (one Pokemon
# more than in the original game, up to these limits), at the player's level.
MAX_PARTY = {'early': 4, 'intermediate': 5, 'advanced': 6}
TIER_MIN = {'early': 63, 'intermediate': 71, 'advanced': 77}
TYPE_ITEM = {'NORMAL': 'PINK_BOW', 'FIGHTING': 'BLACKBELT_I', 'FLYING': 'SHARP_BEAK', 'POISON': 'POISON_BARB',
             'GROUND': 'SOFT_SAND', 'ROCK': 'HARD_STONE', 'BUG': 'SILVERPOWDER', 'GHOST': 'SPELL_TAG',
             'STEEL': 'METAL_COAT', 'FIRE': 'CHARCOAL', 'WATER': 'MYSTIC_WATER', 'GRASS': 'MIRACLE_SEED',
             'ELECTRIC': 'MAGNET', 'PSYCHIC_TYPE': 'TWISTEDSPOON', 'ICE': 'NEVERMELTICE', 'DRAGON': 'DRAGON_FANG',
             'DARK': 'BLACKGLASSES'}
BERRIES = ['GOLD_BERRY', 'MIRACLEBERRY']
# status moves worth a slot, best first
STATUS = ['SPORE', 'SLEEP_POWDER', 'HYPNOSIS', 'LOVELY_KISS', 'THUNDER_WAVE', 'STUN_SPORE', 'GLARE',
          'CONFUSE_RAY']
# Phase 1.11.13.1: without the stat moves, Toxic and Sing, on which the trainer
# AI spends turns, without recovery, which classes without the full AI use at any HP, and without Hyper Beam and DynamicPunch.
# damaging moves the generator never picks (inconsistent or self-destructive)
NEVER = {'HYPER_BEAM', 'DYNAMICPUNCH', 'ZAP_CANNON', 'SELFDESTRUCT', 'EXPLOSION', 'DREAM_EATER', 'FISSURE', 'HORN_DRILL', 'GUILLOTINE', 'SHEER_COLD',
         'RETURN', 'FRUSTRATION', 'HIDDEN_POWER', 'PRESENT', 'SONICBOOM', 'DRAGON_RAGE', 'SUPER_FANG',
         'FALSE_SWIPE', 'SNORE', 'BIDE', 'COUNTER', 'MIRROR_COAT', 'FUTURE_SIGHT', 'PURSUIT', 'RAGE',
         'STRUGGLE', 'SPIT_UP', 'BEAT_UP', 'FURY_CUTTER', 'ROLLOUT', 'TRIPLE_KICK', 'SKY_ATTACK',
         'SKULL_BASH', 'RAZOR_WIND', 'SOLARBEAM', 'FOCUS_PUNCH', 'MAGNITUDE', 'THIEF', 'REVERSAL', 'FLAIL'}
FIXED = {'SEISMIC_TOSS': 70, 'NIGHT_SHADE': 70, 'PSYWAVE': 55}
PENALTY = {'HYPER_BEAM': 0.5, 'GIGA_DRAIN': 0.9, 'DIG': 0.75, 'FLY': 0.75, 'OUTRAGE': 0.85,
           'PETAL_DANCE': 0.85, 'THRASH': 0.85, 'DOUBLE_EDGE': 0.85, 'TAKE_DOWN': 0.8, 'SUBMISSION': 0.8,
           'HI_JUMP_KICK': 0.8, 'JUMP_KICK': 0.85, 'THUNDER': 0.9, 'BLIZZARD': 0.9, 'FIRE_BLAST': 0.95,
           'ZAP_CANNON': 0.7, 'DYNAMICPUNCH': 0.7, 'MEGA_PUNCH': 0.85, 'MEGA_KICK': 0.8}


def lines(path): return open(os.path.join(ROOT, path)).read().split('\n')


def consts(path, prefix=r'\s*const (\w+)'):
    out, k = [], 0
    for l in lines(path):
        m = re.match(r'\s*const_def\s*(\d+)?', l)
        if m: k = int(m.group(1) or 0); continue
        m = re.match(r'\s*const_next (\d+)', l)
        if m: k = int(m.group(1)); continue
        m = re.match(r'\s*const_skip', l)
        if m: k += 1; continue
        m = re.match(prefix, l)
        if m: out.append((m.group(1), k)); k += 1
    return out


SPECIES = [n for n, i in consts('constants/pokemon_constants.asm') if 1 <= i <= 251]
MOVES = {}
for l in lines('data/moves/moves.asm'):
    m = re.match(r'\s*move (\w+),\s*(\w+),\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+),\s*(\d+)', l)
    if m: MOVES[m.group(1)] = dict(effect=m.group(2), power=int(m.group(3)), type=m.group(4), acc=int(m.group(5)))
BASE = {}
for f in os.listdir(os.path.join(ROOT, 'data/pokemon/base_stats')):
    t = open(os.path.join(ROOT, 'data/pokemon/base_stats', f)).read()
    sp = re.search(r'db (\w+) ; \d+', t).group(1)
    types = re.search(r'db (\w+), (\w+) ; type', t).groups()
    exp = int(re.search(r'db (\d+) ; base exp', t).group(1))
    stats = [int(x) for x in re.search(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\n', t).groups()]
    tm = re.search(r'tmhm (.*)', t); tm = [x.strip() for x in tm.group(1).split(',')] if tm and tm.group(1).strip() else []
    BASE[sp] = dict(types=types, exp=exp, tm=set(tm), atk=stats[1], spa=stats[4])
# evolutions and learnsets, in species order
EVOS, LEARN, cur, part = {}, {}, None, 0
order = [l.split('dw ')[1].strip() for l in lines('data/pokemon/evos_attacks_pointers.asm') if 'dw ' in l]
label_sp = dict(zip(order, SPECIES))
for l in lines('data/pokemon/evos_attacks.asm'):
    m = re.match(r'(\w+)EvosAttacks:', l)
    if m: cur = label_sp[m.group(0)[:-1]]; EVOS[cur] = []; LEARN[cur] = []; part = 0; continue
    if cur is None: continue
    if re.match(r'\s*db 0', l): part += 1; continue
    m = re.match(r'\s*db (EVOLVE_\w+), (.*)', l)
    if m and part == 0:
        a = [x.strip() for x in m.group(2).split(',')]
        EVOS[cur].append((m.group(1), a[0], a[-1])); continue
    m = re.match(r'\s*db (\d+), (\w+)', l)
    if m and part == 1: LEARN[cur].append((int(m.group(1)), m.group(2)))
PRE = {}
for sp, ev in EVOS.items():
    for _, _, to in ev: PRE.setdefault(to, sp)


def pick(name, options):
    return options[int(hashlib.md5(name.encode()).hexdigest(), 16) % len(options)]


def evolve(sp, level, who):
    """The form a trainer's Pokemon would have at this level."""
    while EVOS.get(sp):
        ev = EVOS[sp]
        lv = [e for e in ev if e[0] == 'EVOLVE_LEVEL']
        if len(ev) == 1 and lv:
            if level < int(lv[0][1]): break
            sp = lv[0][2]; continue
        if len(ev) == 1 and ev[0][0] == 'EVOLVE_STAT' and level < int(ev[0][1]): break
        opts = [e for e in ev if e[0] != 'EVOLVE_LEVEL' or level >= int(e[1])]
        if not opts: break
        sp = pick(who + sp, [e[2] for e in opts])
    return sp


def legal_moves(sp, level):
    out, s = set(BASE[sp]['tm']), sp
    while s:
        out |= {m for l, m in LEARN[s] if l <= level}
        s = PRE.get(s)
    return {m for m in out if m in MOVES and m != 'NO_MOVE'}


def score(m, sp):
    d = MOVES[m]
    if m in NEVER: return 0
    p = FIXED.get(m, d['power'])
    if p == 0: return 0
    if d['effect'] in ('EFFECT_MULTI_HIT', 'EFFECT_POISON_MULTI_HIT'): p *= 3
    if d['effect'] == 'EFFECT_DOUBLE_HIT': p *= 2
    p *= d['acc'] / 100 * PENALTY.get(m, 1)
    if d['type'] in BASE[sp]['types'] and m not in FIXED: p *= 1.5
    special = d['type'] in ('FIRE', 'WATER', 'GRASS', 'ELECTRIC', 'PSYCHIC_TYPE', 'ICE', 'DRAGON', 'DARK')
    p *= (BASE[sp]['spa'] if special else BASE[sp]['atk']) / 100
    return p


def moveset(sp, level):
    """Up to 4 legal moves: STAB, coverage of new types, one status move."""
    legal = legal_moves(sp, level)
    # ties broken by name: iterating a set is not stable between runs (Phase 1.8.4)
    dmg = sorted((m for m in legal if score(m, sp) > 0), key=lambda m: (-score(m, sp), m))
    chosen, types = [], set()
    def add(m): chosen.append(m); types.add(MOVES[m]['type'])
    for t in BASE[sp]['types']:                       # best move of each own type
        best = next((m for m in dmg if MOVES[m]['type'] == t), None)
        if best and score(best, sp) >= 40 and best not in chosen: add(best)
    for m in dmg:                                     # coverage: new types, Normal last
        if len(chosen) >= 3: break
        if MOVES[m]['type'] not in types and MOVES[m]['type'] != 'NORMAL' and score(m, sp) >= 35: add(m)
    if len(chosen) < 2:
        for m in dmg:
            if MOVES[m]['type'] not in types: add(m); break
    for m in STATUS:                                  # one status move if any is legal
        if m in legal and m not in chosen: chosen.append(m); break
    for m in dmg:                                     # fill: new types first, then anything
        if len(chosen) >= 4: break
        if MOVES[m]['type'] not in types and score(m, sp) >= 30: add(m)
    for m in dmg:
        if len(chosen) >= 4: break
        if m not in chosen: add(m)
    if not chosen: chosen = [m for _, m in LEARN[sp] if _ <= level][-4:]
    return chosen[:4] + ['NO_MOVE'] * (4 - len(chosen[:4]))


# ---- parties.asm
CLASS_IDS = {}
cls = None
for l in lines('constants/trainer_constants.asm'):
    m = re.match(r'\s*trainerclass (\w+)', l)
    if m: cls = m.group(1); CLASS_IDS[cls] = []; continue
    m = re.match(r'\s*const (\w+)', l)
    if m and cls: CLASS_IDS[cls].append(m.group(1))
SRC = subprocess.run(['git', 'show', f'{BASE_REV}:data/trainers/parties.asm'], cwd=ROOT,
                     capture_output=True, text=True, check=True).stdout


def find_block(cls, tid):
    n = CLASS_IDS[cls].index(tid) + 1
    m = re.search(rf'\t; {cls} \({n}\)\n\tdb "([^"]*)@", (\w+)\n(.*?)\tdb -1 ; end\n', SRC, re.S)
    assert m, (cls, tid)
    mons = []
    for l in m.group(3).strip('\n').split('\n'):
        f = [x.strip() for x in l.strip()[3:].split(',')]
        t = m.group(2)
        mon = dict(level=int(f[0]), species=f[1], item='NO_ITEM', moves=None)
        if t in ('TRAINERTYPE_ITEM', 'TRAINERTYPE_ITEM_MOVES'): mon['item'] = f[2]
        if t == 'TRAINERTYPE_MOVES': mon['moves'] = f[2:6]
        if t == 'TRAINERTYPE_ITEM_MOVES': mon['moves'] = f[3:7]
        mons.append(mon)
    return m, m.group(1), mons


def class_pool(cls):
    pool = []
    for m in re.finditer(rf'\t; {cls} \(\d+\)\n\tdb "[^"]*@", \w+\n(.*?)\tdb -1', SRC, re.S):
        for l in m.group(1).strip('\n').split('\n'):
            sp = l.strip()[3:].split(',')[1].strip()
            if sp not in pool: pool.append(sp)
    return pool


def trainers_on(mapname):
    return [(a, b) for a, b in re.findall(r'^\s*trainer (\w+), (\w+),', open(os.path.join(ROOT, 'maps', mapname + '.asm')).read(), re.M)]


def exp_of(mons):
    return sum(BASE[x['species']]['exp'] * x['level'] // 7 * 3 // 2 for x in mons)


def plan():
    used_elsewhere = {}
    for f in os.listdir(os.path.join(ROOT, 'maps')):
        if not f.endswith('.asm'): continue
        for a, b in re.findall(r'^\s*(?:trainer|loadtrainer) (\w+), (\w+)', open(os.path.join(ROOT, 'maps', f)).read(), re.M):
            used_elsewhere.setdefault((a, b), set()).add(f[:-4])
    out = []
    for mapname, (tier, lo, hi) in ROUTES.items():
        ts = trainers_on(mapname)
        for i, (cls, tid) in enumerate(ts):
            assert used_elsewhere[(cls, tid)] == {mapname}, (cls, tid, used_elsewhere[(cls, tid)])
            m, name, before = find_block(cls, tid)
            ace = lo + round((hi - lo) * i / max(1, len(ts) - 1))
            n0 = len(before)
            n = min(MAX_PARTY[tier], n0 + 1) if n0 < MAX_PARTY[tier] else n0
            who = f'{cls}/{name}'
            species = [evolve(x['species'], ace, who) for x in before]
            pool = [evolve(s, ace, who + s) for s in class_pool(cls)]
            pool = [s for s in dict.fromkeys(pool) if s not in species]
            have_types = {t for s in species for t in BASE[s]['types']}
            pool.sort(key=lambda s: (-len(set(BASE[s]['types']) - have_types), pick(who + s, list(range(97)))))
            for k in range(len(species) - 1):             # another of the class instead of a repeated species
                if species[k] in species[k + 1:] and pool: species[k] = pool.pop(0)
            while len(species) < n and pool:
                species.insert(0, pool.pop(0))
            after = []
            for k, sp in enumerate(species):
                lv = ace - (len(species) - 1 - k) if k < len(species) - 1 else ace
                lv = max(lv, ace - 3, TIER_MIN[tier])
                sp = evolve(sp, lv, who)
                after.append(dict(level=lv, species=sp, moves=moveset(sp, lv), item='NO_ITEM'))
            acem = after[-1]
            dmg = [x for x in acem['moves'] if x != 'NO_MOVE' and MOVES[x]['power'] > 0]
            t = MOVES[dmg[0]]['type'] if dmg else BASE[acem['species']]['types'][0]
            acem['item'] = TYPE_ITEM.get(t, 'GOLD_BERRY') if len(after) == 1 and dmg else 'GOLD_BERRY'
            if tier == 'advanced':
                for k, x in enumerate(after[:-1]):
                    x['item'] = BERRIES[k % 2]
            out.append(dict(map=mapname, tier=tier, cls=cls, tid=tid, name=name, block=m, before=before, after=after))
    return out


def render(t):
    items = any(x['item'] != 'NO_ITEM' for x in t['after'])
    kind = 'TRAINERTYPE_ITEM_MOVES' if items else 'TRAINERTYPE_MOVES'
    n = CLASS_IDS[t['cls']].index(t['tid']) + 1
    s = f'\t; {t["cls"]} ({n})\n\tdb "{t["name"]}@", {kind}\n'
    for x in t['after']:
        s += f'\tdb {x["level"]:2d}, {x["species"] + ",":11} ' + (f'{x["item"]}, ' if items else '') + ', '.join(x['moves']) + '\n'
    return s + '\tdb -1 ; end\n'


def name(sp): return sp.replace('_', ' ').title().replace('Nidoran F', 'Nidoran♀').replace('Nidoran M', 'Nidoran♂')


def audit(ps):
    tiers = OrderedDict()
    for t in ps: tiers.setdefault(t['tier'], []).append(t)
    o = ['# Kanto trainers (Phases 1.8.1 and 1.11.13)', '',
         'Generated by [tools/kanto_trainers/rebalance.py](../tools/kanto_trainers/rebalance.py); do not edit by hand.',
         'Experience is what one Pokémon gets for defeating the whole party alone (trainer bonus included, no Lucky Egg).', '']
    for tier, ts in tiers.items():
        lv = [x['level'] for t in ts for x in t['after']]
        o += [f'## {tier.capitalize()} ({min(lv)}–{max(lv)})', '',
              '| Route | Trainer | Before | After | Experience before → after |', '|---|---|---|---|---:|']
        for t in ts:
            b = ', '.join(f'{name(x["species"])} {x["level"]}' for x in t['before'])
            a = '<br>'.join(f'{name(x["species"])} {x["level"]}' + (f' @ {name(x["item"])}' if x['item'] != 'NO_ITEM' else '')
                            + ': ' + ', '.join(name(m) for m in x['moves'] if m != 'NO_MOVE') for x in t['after'])
            o.append(f'| {t["map"].replace("Route", "Route ").replace("South", " South")} | {name(t["cls"])} {t["name"].title()} | {b} | {a} | {exp_of(t["before"]):,} → {exp_of(t["after"]):,} |')
        o += ['', f'Total experience: {sum(exp_of(t["before"]) for t in ts):,} → {sum(exp_of(t["after"]) for t in ts):,}.', '']
    return '\n'.join(o)


if __name__ == '__main__':
    ps = plan()
    if '--check' in sys.argv:
        for t in ps: print(t['map'], t['cls'], t['name'], [(x['species'], x['level'], x['item'], x['moves']) for x in t['after']])
        sys.exit(0)
    new = open(PARTIES).read()
    for t in ps:
        n = CLASS_IDS[t['cls']].index(t['tid']) + 1
        new, k = re.subn(rf'\t; {t["cls"]} \({n}\)\n.*?\tdb -1 ; end\n', lambda _: render(t), new, count=1, flags=re.S)
        assert k == 1, (t['cls'], n)
    open(PARTIES, 'w').write(new)
    open(AUDIT, 'w').write(audit(ps) + '\n')
    print(f'{len(ps)} trainers rewritten; audit in {os.path.relpath(AUDIT, ROOT)}')
