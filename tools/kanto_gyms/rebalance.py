#!/usr/bin/env python3
"""Phase 1.8.2: rebalance the 8 Kanto gyms (leaders and gym trainers).

    python3 tools/kanto_gyms/rebalance.py          # rewrite their parties
    python3 tools/kanto_gyms/rebalance.py --check  # only print the plan

Leaders' aces follow when each gym can be reached (Phase 1.8.4, see
docs/BALANCE.md): the gyms open on arrival in Kanto (Vermilion, Cerulean,
Celadon, Saffron) 57-61 (Misty 57, see docs/BALANCE.md); Fuchsia 67, Pewter and Cinnabar 68-69 and Viridian
(7 badges) 70, as in Phase 1.8.2.
Each ace sits above every route trainer reachable before that gym, so the
gyms can still be fought in any order. Each leader keeps a
six-Pokemon team of their type (Blue keeps his mixed team); gym trainers sit
3-8 levels below their leader and gain at most one Pokemon of the gym's type.
Red, the Elite Four and the rival are not touched. Species, moves and items
use the legal-moveset logic of tools/kanto_trainers/rebalance.py, and the
"before" parties are read from git at its BASE_REV, so running this again
gives the same result. The audit goes to docs/KANTO_GYMS.md.
"""
import importlib.util, os, re, sys
from collections import OrderedDict
# the route generator, loaded by path (both scripts are named rebalance.py)
_spec = importlib.util.spec_from_file_location('kanto_route_rebalance', os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '..', 'kanto_trainers', 'rebalance.py'))
R = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(R)

AUDIT = os.path.join(R.ROOT, 'docs', 'KANTO_GYMS.md')
# gym map -> (type, leader, leader ace level, leader team in order, ace last)
# Before Phase 1.8.4 every ace was 65-70; see docs/BALANCE.md for the evidence.
ROUTE_TIER_BEFORE = {'VermilionGym': 'early', 'CeruleanGym': 'early', 'CeladonGym': 'early', 'SaffronGym': 'early',
                     'FuchsiaGym': 'intermediate', 'PewterGym': 'advanced', 'SeafoamGym': 'advanced', 'ViridianGym': 'advanced'}
GYMS = OrderedDict([
    ('VermilionGym', ('ELECTRIC', ('LT_SURGE', 'LT_SURGE1'), 59,
                      ['ELECTRODE', 'MAGNETON', 'AMPHAROS', 'JOLTEON', 'RAICHU', 'ELECTABUZZ'])),
    ('CeruleanGym',  ('WATER', ('MISTY', 'MISTY1'), 57,
                      ['GOLDUCK', 'QUAGSIRE', 'VAPOREON', 'LAPRAS', 'KINGDRA', 'STARMIE'])),
    ('CeladonGym',   ('GRASS', ('ERIKA', 'ERIKA1'), 60,
                      ['TANGELA', 'JUMPLUFF', 'EXEGGUTOR', 'VILEPLUME', 'VICTREEBEL', 'BELLOSSOM'])),
    ('SaffronGym',   ('PSYCHIC_TYPE', ('SABRINA', 'SABRINA1'), 61,
                      ['HYPNO', 'GIRAFARIG', 'MR__MIME', 'SLOWBRO', 'ESPEON', 'ALAKAZAM'])),
    ('FuchsiaGym',   ('POISON', ('JANINE', 'JANINE1'), 67,
                      ['ARIADOS', 'VENOMOTH', 'NIDOKING', 'WEEZING', 'MUK', 'CROBAT'])),
    ('PewterGym',    ('ROCK', ('BROCK', 'BROCK1'), 68,
                      ['OMASTAR', 'KABUTOPS', 'AERODACTYL', 'TYRANITAR', 'GOLEM', 'RHYDON'])),
    ('SeafoamGym',   ('FIRE', ('BLAINE', 'BLAINE1'), 69,
                      ['MAGCARGO', 'NINETALES', 'HOUNDOOM', 'RAPIDASH', 'MAGMAR', 'ARCANINE'])),
    ('ViridianGym',  (None, ('BLUE', 'BLUE1'), 70,
                      ['PIDGEOT', 'ALAKAZAM', 'RHYDON', 'GYARADOS', 'EXEGGUTOR', 'ARCANINE'])),
])
LEADER_SPREAD = [5, 4, 3, 2, 1, 0]   # levels below the ace, first to last
TRAINER_MAX = 4                      # gym trainers' party size cap (never shrinks)


def gym_trainers(mapname):
    """(class, id) of the gym's trainers, in map order, leader excluded."""
    t = open(os.path.join(R.ROOT, 'maps', mapname + '.asm')).read()
    leader = GYMS[mapname][1]
    out = []
    for a, b in re.findall(r'^\s*(?:trainer|loadtrainer) (\w+), (\w+)', t, re.M):
        if (a, b) != leader and (a, b) not in out: out.append((a, b))
    return out


def held_items(after, who):
    """Type item on the ace, berries on the rest (as the advanced route tier)."""
    for k, x in enumerate(after[:-1]): x['item'] = R.BERRIES[k % 2]
    ace = after[-1]
    dmg = [m for m in ace['moves'] if m != 'NO_MOVE' and R.MOVES[m]['power'] > 0]
    ace['item'] = R.TYPE_ITEM.get(R.MOVES[dmg[0]]['type'], 'GOLD_BERRY') if dmg else 'GOLD_BERRY'


def mon(sp, lv): return dict(level=lv, species=sp, moves=R.moveset(sp, lv), item='NO_ITEM')


def plan():
    out = []
    for mapname, (typ, (lcls, lid), ace, team) in GYMS.items():
        m, name, before = R.find_block(lcls, lid)
        after = [mon(sp, ace - d) for sp, d in zip(team, LEADER_SPREAD)]
        held_items(after, lcls)
        out.append(dict(map=mapname, role='leader', type=typ, cls=lcls, tid=lid, name=name, before=before, after=after))
        ts = gym_trainers(mapname)
        for i, (cls, tid) in enumerate(ts):
            m, name, before = R.find_block(cls, tid)
            who = f'{cls}/{name}'
            tace = ace - 7 + round(4 * i / max(1, len(ts) - 1))   # ace-7 .. ace-3
            species = [R.evolve(x['species'], tace, who) for x in before]
            n = max(len(species), min(TRAINER_MAX, len(species) + 1))
            pool = [s for s in team if s not in species]
            while len(species) < n and pool:
                species.insert(0, pool.pop(R.pick(who, list(range(len(pool))))))
            after = []
            for k, sp in enumerate(species):
                lv = max(tace - (len(species) - 1 - k), tace - 3)
                sp = R.evolve(sp, lv, who)
                after.append(mon(sp, lv))
            held_items(after, who)
            out.append(dict(map=mapname, role='trainer', type=typ, cls=cls, tid=tid, name=name, before=before, after=after))
    return out


def audit(ps):
    o = ['# Kanto gyms (Phase 1.8.2)', '',
         'Generated by [tools/kanto_gyms/rebalance.py](../tools/kanto_gyms/rebalance.py); do not edit by hand.',
         'Leaders are listed in the order the gyms are usually reached. Experience is what one Pokémon gets for',
         'defeating the whole party alone (trainer bonus included, no Lucky Egg). Red is unchanged.', '']
    gyms = OrderedDict()
    for t in ps: gyms.setdefault(t['map'], []).append(t)
    for g, ts in gyms.items():
        o += [f'## {re.sub(r"(?<!^)(?=[A-Z])", " ", g)}', '', '| Trainer | Before | After | Experience before → after |', '|---|---|---|---:|']
        for t in ts:
            b = ', '.join(f'{R.name(x["species"])} {x["level"]}' for x in t['before'])
            a = '<br>'.join(f'{R.name(x["species"])} {x["level"]}' + (f' @ {R.name(x["item"])}' if x['item'] != 'NO_ITEM' else '')
                            + ': ' + ', '.join(R.name(m) for m in x['moves'] if m != 'NO_MOVE') for x in t['after'])
            who = R.name(t['cls']) + ('' if t['role'] == 'leader' else ' ' + t['name'].title())
            o.append(f'| {who} | {b} | {a} | {R.exp_of(t["before"]):,} → {R.exp_of(t["after"]):,} |')
        o.append('')
    return '\n'.join(o)


def actual(text, t):
    """The party of t as written in text (for the audit)."""
    n = R.CLASS_IDS[t['cls']].index(t['tid']) + 1
    m = re.search(rf'\t; {t["cls"]} \({n}\)\n\tdb "[^"]*@", (\w+)\n(.*?)\tdb -1 ; end\n', text, re.S)
    out = []
    for l in m.group(2).strip('\n').split('\n'):
        f = [x.strip() for x in l.strip()[3:].split(',')]
        items = m.group(1) == 'TRAINERTYPE_ITEM_MOVES'
        out.append(dict(level=int(f[0]), species=f[1], item=f[2] if items else 'NO_ITEM', moves=f[3:7] if items else f[2:6]))
    return out


if __name__ == '__main__':
    # --gyms=VermilionGym,...: rewrite only these gyms and keep the others as
    # they are in data/trainers/parties.asm (Phase 1.8.4 changed only the
    # four gyms open on arrival).
    only = next((a.split('=', 1)[1].split(',') for a in sys.argv if a.startswith('--gyms=')), None)
    ps = plan()
    if '--check' in sys.argv:
        for t in ps: print(t['map'], t['cls'], t['name'], [(x['species'], x['level'], x['item'], x['moves']) for x in t['after']])
        sys.exit(0)
    new = open(R.PARTIES).read()
    for t in ps:
        if only and t['map'] not in only: continue
        n = R.CLASS_IDS[t['cls']].index(t['tid']) + 1
        new, k = re.subn(rf'\t; {t["cls"]} \({n}\)\n.*?\tdb -1 ; end\n', lambda _: R.render(t), new, count=1, flags=re.S)
        assert k == 1, (t['cls'], n)
    open(R.PARTIES, 'w').write(new)
    for t in ps: t['after'] = actual(new, t)   # the audit shows what the ROM really contains
    open(AUDIT, 'w').write(audit(ps) + '\n')
    n = sum(1 for t in ps if not only or t['map'] in only)
    print(f'{n} trainers rewritten; audit in {os.path.relpath(AUDIT, R.ROOT)}')
