#!/usr/bin/env python3
"""Phase 1.8.4: experience model of the post-Elite Four progression.

    python3 tools/balance/curve.py [start level] [team size] [party share %]

Reads the trainer parties from data/trainers/parties.asm and prints, for each
step of Kanto, the trainer experience available and the level a player team
would have, next to the opponents' levels. Model (Generation II rules):
experience per defeated Pokemon = base exp * level / 7 * 1.5 (trainer), split
evenly over the team (every member fights in turn, no Exp. Share, no Lucky
Egg); wild Pokemon are ignored (Kanto's wild levels, 2-45, give little).
"""
import importlib.util, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def load(name, path):
    s = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path)); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m
R = load('routes', 'tools/kanto_trainers/rebalance.py')
G = load('gyms', 'tools/kanto_gyms/rebalance.py')
SRC = open(os.path.join(ROOT, 'data/trainers/parties.asm')).read()
GROWTH = {}
for f in os.listdir(os.path.join(ROOT, 'data/pokemon/base_stats')):
    t = open(os.path.join(ROOT, 'data/pokemon/base_stats', f)).read()
    GROWTH[re.search(r'db (\w+) ; \d+', t).group(1)] = re.search(r'db (GROWTH_\w+)', t).group(1)


def party(cls, n):
    m = re.search(rf'\t; {cls} \({n}\)\n\tdb "[^"]*@", \w+\n(.*?)\tdb -1', SRC, re.S)
    return [(int(l.strip()[3:].split(',')[0]), l.strip()[3:].split(',')[1].strip()) for l in m.group(1).strip('\n').split('\n')]


def exp(mons): return sum(R.BASE[s]['exp'] * l // 7 * 3 // 2 for l, s in mons)


def trainers(mapname):
    t = open(os.path.join(ROOT, 'maps', mapname + '.asm')).read()
    out = []
    for c, i in re.findall(r'^\s*(?:trainer|loadtrainer) (\w+), (\w+)', t, re.M):
        k = (c, R.CLASS_IDS[c].index(i) + 1)
        if k not in out: out.append(k)
    return out


def exp_at(growth, n):
    return {'GROWTH_FAST': 4 * n ** 3 // 5, 'GROWTH_MEDIUM_SLOW': int(6 * n ** 3 / 5 - 15 * n ** 2 + 100 * n - 140),
            'GROWTH_SLOW': 5 * n ** 3 // 4}.get(growth, n ** 3)


def level_of(growth, e):
    n = 1
    while n < 100 and exp_at(growth, n + 1) <= e: n += 1
    return n


def route_exp(tiers):
    return sum(exp(party(*k)) for m, (t, _, _) in R.ROUTES.items() if t in tiers for k in trainers(m))


def gym_exp(maps): return sum(exp(party(*k)) for m in maps for k in trainers(m))


STEPS = [  # label, cumulative experience sources, opponents met at that point
    ('Arrival in Vermilion', [], 'early routes 66-70'),
    ('After the early routes', [('routes', ['early'])], 'early gyms (Surge, Misty, Erika, Sabrina)'),
    ('After the early gyms', [('routes', ['early']), ('gyms', ['VermilionGym', 'CeruleanGym', 'CeladonGym', 'SaffronGym'])],
     'intermediate routes 74-78'),
    ('After the intermediate routes', [('routes', ['early', 'intermediate']), ('gyms', ['VermilionGym', 'CeruleanGym', 'CeladonGym', 'SaffronGym'])],
     'Janine'),
    ('After Janine and the advanced routes', [('routes', ['early', 'intermediate', 'advanced']),
     ('gyms', ['VermilionGym', 'CeruleanGym', 'CeladonGym', 'SaffronGym', 'FuchsiaGym'])], 'Brock, Blaine'),
    ('After seven gyms', [('routes', ['early', 'intermediate', 'advanced']),
     ('gyms', ['VermilionGym', 'CeruleanGym', 'CeladonGym', 'SaffronGym', 'FuchsiaGym', 'PewterGym', 'SeafoamGym'])], 'Blue'),
    ('After all 16 badges', [('routes', ['early', 'intermediate', 'advanced']), ('gyms', list(G.GYMS))], 'Elite Four rematch 82-91, Red 91-95'),
]


def main(start=68, team=9, share=50):
    print(f'Player team: {team} Pokemon starting at level {start}, party share {share}%\n')
    print('| Point | Trainer experience so far | Level (medium fast) | Level (medium slow) | Level (slow) | Next opponents | Their aces |')
    print('|---|---:|---:|---:|---:|---|---|')
    aces = {'early routes 66-70': '66-70', 'early gyms (Surge, Misty, Erika, Sabrina)': ', '.join(str(G.GYMS[m][2]) for m in ['VermilionGym', 'CeruleanGym', 'CeladonGym', 'SaffronGym']),
            'intermediate routes 74-78': '74-78', 'Janine': str(G.GYMS['FuchsiaGym'][2]), 'Brock, Blaine': f"{G.GYMS['PewterGym'][2]}, {G.GYMS['SeafoamGym'][2]}",
            'Blue': str(G.GYMS['ViridianGym'][2]), 'Elite Four rematch 82-91, Red 91-95': '86-91, 95'}
    for label, src, nxt in STEPS:
        e = sum(route_exp(v) if k == 'routes' else gym_exp(v) for k, v in src)
        party_ = min(team, 6)   # a larger team takes turns in a party of six
        each = e * (100 + share * (party_ - 1)) // (100 * team)
        lv = [level_of(g, exp_at(g, start) + each) for g in ('GROWTH_MEDIUM_FAST', 'GROWTH_MEDIUM_SLOW', 'GROWTH_SLOW')]
        print(f'| {label} | {e:,} | {lv[0]} | {lv[1]} | {lv[2]} | {nxt} | {aces[nxt]} |')
    one = sum(exp(party(c, 2)) for c in ('WILL', 'KOGA', 'BRUNO', 'KAREN', 'CHAMPION'))
    orig = sum(exp(party(c, 1)) for c in ('WILL', 'KOGA', 'BRUNO', 'KAREN', 'CHAMPION'))
    print(f'\nOne League challenge gives {orig:,} (original teams) or {one:,} (rematch) trainer experience.')


if __name__ == '__main__':
    a = [int(x) for x in sys.argv[1:]]
    main(*a)
