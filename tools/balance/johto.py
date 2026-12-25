#!/usr/bin/env python3
"""Phase 1.11.1: progression model of the Johto campaign.

    python3 tools/balance/johto.py                 # the tables of docs/BALANCE.md
    python3 tools/balance/johto.py --route         # what each player meets, leg by leg
    python3 tools/balance/johto.py --trainers      # every trainer next to the player's level
    python3 tools/balance/johto.py --wander 1.0    # half as many or more wild battles

Walks the real maps (world.py), meets their trainers and wild Pokemon, and
gives every party member the experience the game would give it, rounding
included, with the Party EXP share. Deterministic: two runs give the same
output. It reads the current trainer parties, so later phases run it again.

Players
  necessary  shortest walk to each goal, meeting as few trainers as possible;
             runs from every wild Pokemon
  explorer   walks the same way, visits every item and trainer of the maps on
             it, and fights the trainers and the wild Pokemon it meets
  complete   the same, plus the side areas

Not modelled: Pokegear rematches, the Bug-Catching Contest, fishing, Headbutt,
Lucky Egg, traded Pokemon, lost battles and Rare Candies.
"""
import argparse, importlib.util, itertools, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import world as W

ROOT = W.ROOT
_s = importlib.util.spec_from_file_location('routes', os.path.join(ROOT, 'tools/kanto_trainers/rebalance.py'))
R = importlib.util.module_from_spec(_s); _s.loader.exec_module(R)
GROWTH = {}
for f in os.listdir(os.path.join(ROOT, 'data/pokemon/base_stats')):
    t = W.read('data/pokemon/base_stats/' + f)
    GROWTH[re.search(r'db (\w+) ; \d+', t).group(1)] = re.search(r'db (GROWTH_\w+)', t).group(1)


def exp_at(sp, n):
    g = GROWTH[sp]
    if g == 'GROWTH_FAST': return 4 * n ** 3 // 5
    if g == 'GROWTH_MEDIUM_SLOW': return max(0, 6 * n ** 3 // 5 - 15 * n ** 2 + 100 * n - 140)
    if g == 'GROWTH_SLOW': return 5 * n ** 3 // 4
    return n ** 3


# ---- trainers
IDS, cur = {}, None
for l in W.read('constants/trainer_constants.asm').split('\n'):
    m = re.match(r'\s*(trainerclass|const) (\w+)', l)
    if m and m.group(1) == 'trainerclass': cur = m.group(2); IDS[cur] = []
    elif m and cur: IDS[cur].append(m.group(2))
PARTY = {}
for c, n, body in re.findall(r'\t; (\w+) \((\d+)\)\n\tdb "[^"]*@", \w+\n(.*?)\tdb -1', W.read('data/trainers/parties.asm'), re.S):
    PARTY[c, int(n)] = [(int(a), b) for a, b in re.findall(r'^\tdb\s+(\d+), (\w+)', body, re.M)]
def party(tid): return PARTY[tid[0], IDS[tid[0]].index(tid[1]) + 1]
def ace(tid): return max(l for l, _ in party(tid))


# ---- wild Pokemon (daytime)
WILD = {}
for src, kind in (('johto_grass', 'grass'), ('kanto_grass', 'grass'), ('johto_water', 'water'), ('kanto_water', 'water')):
    for mc, body in re.findall(r'def_\w+_wildmons (\w+)\n(.*?)end_\w+_wildmons', W.read(f'data/wild/{src}.asm'), re.S):
        rate = int(re.search(r'db (\d+) percent', body).group(1))
        if kind == 'grass': body = body.split('; day')[1].split('; nite')[0]
        WILD[mc, kind] = (rate / 100, [(int(a), b) for a, b in re.findall(r'db (\d+), ([A-Z]\w+)', body)])
CHANCE = {'grass': [.30, .30, .20, .10, .05, .04, .01], 'water': [.60, .30, .10]}


# ---- the campaign: (leader, goals, script battles, maps on the way, side maps)
def G(mc, script): return mc, script
RIVAL = {'CYNDAQUIL': 'TOTODILE', 'TOTODILE': 'CHIKORITA', 'CHIKORITA': 'CYNDAQUIL'}
SURF = {'water': True, 'cut': True}
LEGS = {
 'FALKNER': dict(start=('NEW_BARK_TOWN', 6, 4), walk={},
    goals=[('ROUTE_30', (17, 5)), ('CHERRYGROVE_CITY', (29, 3)), ('NEW_BARK_TOWN', (6, 4)), ('VIOLET_GYM', 'VioletGymFalknerScript')],
    script=[('RIVAL1', 'RIVAL1_1_{}')], maps='ROUTE_29 ROUTE_30 ROUTE_31 SPROUT_TOWER_1F SPROUT_TOWER_2F SPROUT_TOWER_3F VIOLET_GYM',
    side=''),
 'BUGSY': dict(walk={}, goals=[('SLOWPOKE_WELL_B1F', 'TrainerGruntM1'), ('AZALEA_GYM', 'AzaleaGymBugsyScript')], script=[],
    maps='ROUTE_32 UNION_CAVE_1F ROUTE_33 SLOWPOKE_WELL_B1F AZALEA_GYM', side=''),
 'WHITNEY': dict(walk={'cut': True}, goals=[('GOLDENROD_GYM', 'GoldenrodGymWhitneyScript')], script=[('RIVAL1', 'RIVAL1_2_{}')],
    maps='ILEX_FOREST ROUTE_34 ROUTE_35 NATIONAL_PARK GOLDENROD_UNDERGROUND ROUTE_36 GOLDENROD_GYM', side=''),
 'MORTY': dict(walk={'cut': True}, goals=[('BURNED_TOWER_1F', (10, 9)), ('ECRUTEAK_GYM', 'EcruteakGymMortyScript')], script=[('RIVAL1', 'RIVAL1_3_{}')],
    maps='ROUTE_37 BURNED_TOWER_1F DANCE_THEATER ECRUTEAK_GYM', side=''),
 'CHUCK': dict(walk=SURF, goals=[('OLIVINE_LIGHTHOUSE_6F', 'OlivineLighthouseJasmine'), ('CIANWOOD_GYM', 'CianwoodGymChuckScript')],
    script=[('MYSTICALMAN', 'EUSINE')], kimono=True,
    maps='ROUTE_38 ROUTE_39 OLIVINE_LIGHTHOUSE_2F OLIVINE_LIGHTHOUSE_3F OLIVINE_LIGHTHOUSE_4F OLIVINE_LIGHTHOUSE_5F ROUTE_40 ROUTE_41 CIANWOOD_GYM', side=''),
 'JASMINE': dict(walk=SURF, goals=[('OLIVINE_LIGHTHOUSE_6F', 'OlivineLighthouseJasmine'), ('CIANWOOD_PHARMACY', 'CianwoodPharmacist'),
    ('OLIVINE_LIGHTHOUSE_6F', 'OlivineLighthouseJasmine'), ('OLIVINE_GYM', 'OlivineGymJasmineScript')], script=[], kimono=True,
    maps='ROUTE_38 ROUTE_39 OLIVINE_LIGHTHOUSE_2F OLIVINE_LIGHTHOUSE_3F OLIVINE_LIGHTHOUSE_4F OLIVINE_LIGHTHOUSE_5F ROUTE_40 ROUTE_41 OLIVINE_GYM', side=''),
 'PRYCE': dict(walk=SURF, goals=[('LAKE_OF_RAGE', 'LakeOfRageLanceScript'), ('MAHOGANY_GYM', 'MahoganyGymPryceScript')], kimono=True,
    script=[('SCIENTIST', 'JED'), ('GRUNTM', 'GRUNTM_17'), ('EXECUTIVEF', 'EXECUTIVEF_2'), ('EXECUTIVEM', 'EXECUTIVEM_4')],
    maps='ROUTE_42 ROUTE_43 LAKE_OF_RAGE TEAM_ROCKET_BASE_B1F TEAM_ROCKET_BASE_B2F TEAM_ROCKET_BASE_B3F MAHOGANY_GYM',
    side='MOUNT_MORTAR_1F_INSIDE'),
 'CLAIR': dict(walk=SURF, goals=[('BLACKTHORN_GYM_1F', 'BlackthornGymClairScript')],
    script=[('GRUNTM', 'GRUNTM_3'), ('SCIENTIST', 'RICH'), ('EXECUTIVEM', 'EXECUTIVEM_3'), ('RIVAL1', 'RIVAL1_4_{}'), ('GRUNTM', 'GRUNTM_24'),
            ('GRUNTM', 'GRUNTM_15'), ('EXECUTIVEM', 'EXECUTIVEM_2'), ('EXECUTIVEF', 'EXECUTIVEF_1'), ('EXECUTIVEM', 'EXECUTIVEM_1')],
    maps='RADIO_TOWER_1F RADIO_TOWER_2F RADIO_TOWER_3F GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES '
         'GOLDENROD_UNDERGROUND_WAREHOUSE RADIO_TOWER_4F RADIO_TOWER_5F ROUTE_44 ICE_PATH_1F ICE_PATH_B1F ICE_PATH_B2F_MAHOGANY_SIDE ICE_PATH_B3F BLACKTHORN_GYM_1F BLACKTHORN_GYM_2F',
    side='UNION_CAVE_B1F UNION_CAVE_B2F RUINS_OF_ALPH_OUTSIDE ROUTE_45 ROUTE_46 DARK_CAVE_BLACKTHORN_ENTRANCE'),
 'WILL': dict(walk=SURF, goals=[('DRAGON_SHRINE', 'DragonShrineElder1Script'), ('NEW_BARK_TOWN', (6, 4)), ('INDIGO_PLATEAU_POKECENTER_1F', 'IndigoPlateauPokecenter1FNurseScript')],
    script=[('RIVAL1', 'RIVAL1_5_{}')], maps='DRAGONS_DEN_B1F ROUTE_45 ROUTE_46 ROUTE_27 ROUTE_26 VICTORY_ROAD',
    side='MOUNT_MORTAR_2F_INSIDE MOUNT_MORTAR_B1F WISE_TRIOS_ROOM'),
}
# After Chuck the player can fly: legs that no longer cross the map on foot (Chuck's town also has the medicine).
FLY = {'JASMINE': (('OLIVINE_CITY', 13, 21), [LEGS['JASMINE']['goals'][0], LEGS['JASMINE']['goals'][3]]),
       'PRYCE': (('ECRUTEAK_CITY', 23, 27), LEGS['PRYCE']['goals']),
       'WILL': (('BLACKTHORN_GYM_1F', 5, 5), [LEGS['WILL']['goals'][0], 'FLY', LEGS['WILL']['goals'][2]])}
LEADERID = {'WILL': ('WILL', 'WILL1')}
# Story battles fought right after a map is explored (the necessary player takes the leg's own list, in order).
AFTER = {'SPROUT_TOWER_3F': [('SAGE', 'LI')], 'RADIO_TOWER_3F': [('EXECUTIVEM', 'EXECUTIVEM_3')],
         'GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES': [('RIVAL1', 'RIVAL1_4_{}')], 'RADIO_TOWER_5F': [('EXECUTIVEM', 'EXECUTIVEM_1')],
         'TEAM_ROCKET_BASE_B2F': [('EXECUTIVEF', 'EXECUTIVEF_2')], 'TEAM_ROCKET_BASE_B3F': [('EXECUTIVEM', 'EXECUTIVEM_4')]}
def leader(n): return LEADERID.get(n) or (n, IDS[n][0])
FIRST, LAST, MIDDLE = ['FALKNER', 'BUGSY', 'WHITNEY', 'MORTY'], ['CLAIR', 'WILL'], ['CHUCK', 'JASMINE', 'PRYCE']
ORDERS = [FIRST + list(o) + LAST for o in itertools.permutations(MIDDLE)]
BLOCK = {('ROUTE_36', 35, 9)}  # Sudowoodo, until Whitney is beaten
KIMONO = [('KIMONO_GIRL', n) for n in ('NAOKO', 'SAYO', 'ZUKI', 'KUNI', 'MIKI')]  # Surf needs all five

TEAMS = {  # species and the map where it is caught (None: starter)
 'Cyndaquil': [('CYNDAQUIL', None), ('PIDGEY', 'ROUTE_30'), ('MAREEP', 'ROUTE_32'), ('GEODUDE', 'UNION_CAVE_1F'), ('ABRA', 'ROUTE_35'), ('TENTACOOL', 'ROUTE_40')],
 'Totodile': [('TOTODILE', None), ('BELLSPROUT', 'ROUTE_31'), ('ZUBAT', 'UNION_CAVE_1F'), ('GROWLITHE', 'ROUTE_35'), ('NIDORAN_M', 'NATIONAL_PARK'), ('MAGNEMITE', 'ROUTE_38')],
 'Chikorita': [('CHIKORITA', None), ('PIDGEY', 'ROUTE_29'), ('SANDSHREW', 'UNION_CAVE_1F'), ('GROWLITHE', 'ROUTE_35'), ('KOFFING', 'BURNED_TOWER_1F'), ('FLAAFFY', 'ROUTE_42')],
}


def wild_at(mc, steps):
    """[(kind, expected encounters)] for a walk of {kind: steps} on a map."""
    return [(k, n * WILD[mc, k][0]) for k, n in sorted(steps.items()) if (mc, k) in WILD]


def count_steps(cells):
    out = {}
    for mc, x, y in cells:
        k = W.get(mc).wild_kind(x, y)
        if k: out.setdefault(mc, {}); out[mc][k] = out[mc].get(k, 0) + 1
    return out


def target(g):
    mc, w = g
    return [(mc, *w)] if isinstance(w, tuple) else W.beside(mc, *W.get(mc).objects[w])


_plan = {}
def plan(profile, order):
    """[(leader, [('wild', map, kind, encounters) | ('trainer', id, map)])], independent of the team."""
    k = (profile, tuple(order))
    if k in _plan: return _plan[k]
    met, beaten, pos, out, toured, surf = set(), set(), None, [], set(), False
    for ld in order:
        L, ev = LEGS[ld], []
        def fight(tid, mc):
            if tid not in beaten: beaten.add(tid); ev.append(('trainer', tid, mc))
        if L.get('kimono') and not surf:
            surf = True
            for t in KIMONO: fight(t, 'DANCE_THEATER')
        scripts, goals, pos = L['script'], L['goals'], L.get('start') or pos
        if ld not in ('PRYCE', 'WILL') and not (ld == 'CLAIR' and profile != 'necessary'):
            for t in scripts: fight(t, 'SCRIPT')
        if 'CHUCK' in order[:order.index(ld)] and ld in FLY: pos, goals = FLY[ld]
        blocked = frozenset() if ld not in ('FALKNER', 'BUGSY', 'WHITNEY') else frozenset(BLOCK)
        walk = {}  # the way to each goal
        for g in goals:
            if g == 'FLY': pos = ('NEW_BARK_TOWN', 6, 4); continue
            p = W.path(pos, target(g), met, blocked=blocked, **L['walk'])
            if not p: raise SystemExit(f'{ld}: no way from {pos} to {g}')
            pos = p[-1]
            st = count_steps(p)
            if profile != 'necessary':
                for mc in st:
                    for kind, n in st[mc].items(): walk.setdefault(mc, {}); walk[mc][kind] = walk[mc].get(kind, 0) + n
                continue
            for mc in dict.fromkeys(n[0] for n in p):
                for kind, n in wild_at(mc, st.get(mc, {})): ev.append(('wild', mc, kind, n))
                for n in p:
                    if n[0] != mc: continue
                    for i in sorted(W.get(mc).sight.get(n[1:], ())):
                        if (mc, i) not in met: met.add((mc, i)); fight(W.get(mc).trainers[i]['id'], mc)
        if profile != 'necessary':
            maps = L['maps'].split() + (L['side'].split() if profile == 'complete' else [])
            for mc in walk:  # maps only crossed on the way
                if mc not in maps or mc in toured:
                    for kind, n in wild_at(mc, walk[mc]): ev.append(('wild', mc, kind, n))
            for mc in maps:
                if mc in toured: continue
                toured.add(mc)
                st = count_steps(W.tour(mc, L['walk'].get('water', False), L['walk'].get('cut', False)))
                st = {k: st.get(mc, {}).get(k, 0) + walk.get(mc, {}).get(k, 0) for k in ('grass', 'water')}
                for kind, n in wild_at(mc, st): ev.append(('wild', mc, kind, n))
                for tr in W.get(mc).trainers:
                    if not L['walk'].get('water') and tr['id'][1] in ('IRENE', 'JENN', 'KATE'): continue  # behind water
                    fight(tr['id'], mc)
                for t in AFTER.get(mc, ()): fight(t, 'SCRIPT')
            if ld == 'CLAIR':
                for n in ('IRENE', 'JENN', 'KATE'): fight(('COOLTRAINERF', n), 'ROUTE_34')
        if ld in ('PRYCE', 'CLAIR', 'WILL'):
            for t in scripts: fight(t, 'SCRIPT')
        out.append((ld, ev))
    _plan[k] = out
    return out


class Player:
    def __init__(self, team, size, share, focus, starter_level=5):
        self.roster = TEAMS[team][:size]; self.share, self.focus = share, focus
        self.mons = [[self.roster[0][0], exp_at(self.roster[0][0], starter_level), 0]]  # species, exp, battles
    def level(self, m):
        n = 2
        while n < 100 and exp_at(m[0], n + 1) <= m[1]: n += 1
        return n
    def levels(self): return [self.level(m) for m in self.mons]
    def party(self): return [(m[0], self.level(m)) for m in self.mons]  # species as caught, not evolved
    def join(self, mc):
        for sp, where in self.roster[1:]:
            if where == mc and sp not in [m[0] for m in self.mons]:
                kind = next(k for k in ('grass', 'water') if (mc, k) in WILD and sp in [s for _, s in WILD[mc, k][1]])
                lv = [(l, c) for (l, s), c in zip(WILD[mc, kind][1], CHANCE[kind]) if s == sp]
                L = round(sum(l * c for l, c in lv) / sum(c for _, c in lv))
                self.mons.append([sp, exp_at(sp, L), min(m[2] for m in self.mons)])
    def beat(self, level, sp, trainer, times=1.0):
        """One opponent, fought by one member; `times` for expected wild battles."""
        weight = lambda i: self.focus if i == 0 and len(self.mons) > 1 else (1 - self.focus) / max(1, len(self.mons) - 1) if len(self.mons) > 1 else 1
        w = [weight(i) for i in range(len(self.mons))]
        i = min(range(len(self.mons)), key=lambda i: (self.mons[i][2] + times) / w[i])
        self.mons[i][2] += times
        e = R.BASE[sp]['exp'] * level // 7
        if trainer: e += e // 2
        for j, m in enumerate(self.mons):
            m[1] += (e if j == i else e * self.share // 100) * times


def play(profile, order, team, size, share, focus='even', wander=1.0, each=None, at=None):
    """Levels of the party when each leader is met: {leader: [levels]}.

    each(leader, trainer, map, party) is called before every trainer, and
    at(leader, party) before every leader."""
    f = 1 / size if focus == 'even' else focus
    pl, out = Player(team, size, share, f), {}
    for ld, events in plan(profile, order):
        for e in events:
            if e[0] == 'wild':
                _, mc, kind, n = e
                pl.join(mc)
                if profile != 'necessary':
                    for (l, s), c in zip(WILD[mc, kind][1], CHANCE[kind]):
                        # one battle at a time, so that they are shared out as in play
                        k = n * wander * c
                        while k > 0: pl.beat(l, s, False, min(1.0, k)); k -= 1
            else:
                tid = (e[1][0], e[1][1].format(RIVAL[pl.roster[0][0]]))
                if each: each(ld, tid, e[2], pl.party())
                for l, s in party(tid): pl.beat(l, s, True)
        for sp, where in pl.roster[1:]:  # everything catchable by now is in the party
            if where in LEGS[ld]['maps'].split(): pl.join(where)
        out[ld] = pl.levels()
        if at: at(ld, pl.party())
        for l, s in party(leader(ld)): pl.beat(l, s, True)
    return out


SHARES = [0, 25, 50, 60, 100]
WANDER = 1.0  # not tuned: 1.0 already gives the levels of the reported playthrough (docs/BALANCE.md)
CANON = ORDERS[0]
def avg(v): return sum(v) / len(v)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--route', action='store_true'); ap.add_argument('--trainers', action='store_true')
    ap.add_argument('--wander', type=float, default=WANDER)
    a = ap.parse_args(); wa = a.wander
    if a.route:
        for prof in ('necessary', 'explorer', 'complete'):
            print(f'\n### {prof}\n')
            for ld, ev in plan(prof, CANON):
                tr = [e for e in ev if e[0] == 'trainer']
                xp = sum(R.BASE[s]['exp'] * l // 7 * 3 // 2 for e in tr for l, s in party((e[1][0], e[1][1].format('TOTODILE'))))
                wl = sum(e[3] for e in ev if e[0] == 'wild')
                wx = sum(e[3] * c * (R.BASE[s]['exp'] * l // 7) for e in ev if e[0] == 'wild' for (l, s), c in zip(WILD[e[1], e[2]][1], CHANCE[e[2]]))
                print(f'- {ld.title()}: {len(tr)} trainers, {xp:,} exp; {wl:.0f} wild encounters, {wx:,.0f} exp'
                      + (': ' + ', '.join(e[1][1] for e in tr) if prof == 'necessary' else ''))
        return
    if a.trainers:
        rows = []
        play('complete', CANON, 'Cyndaquil', 4, 50, wander=wa, each=lambda ld, t, mc, lv: rows.append((ld, t, mc, [l for _, l in lv])))
        print('| Before | Map | Trainer | Party | Ace | Player (average) | Gap |\n|---|---|---|---|---:|---:|---:|')
        for ld, t, mc, lv in rows:
            print(f"| {ld.title()} | {mc} | {t[0]} {t[1]} | {', '.join(f'{l} {s.title()}' for l, s in party(t))} | {ace(t)} | {avg(lv):.0f} | {ace(t) - avg(lv):+.0f} |")
        return
    print('### Average party level when each leader is met (three teams of up to six)\n')
    print('| Leader | Ace | ' + ' | '.join(f'{p.title()} {s or "OFF"}{"%" if s else ""}' for p in ('necessary', 'explorer', 'complete') for s in SHARES) + ' |')
    print('|---|---:|' + '---:|' * 15)
    T = {(p, s): [play(p, CANON, t, 6, s, wander=wa) for t in TEAMS] for p in ('necessary', 'explorer', 'complete') for s in SHARES}
    for ld in CANON:
        print(f'| {ld.title()} | {ace(leader(ld))} | ' + ' | '.join(f'{avg([avg(x[ld]) for x in T[p, s]]):.0f}' for p in ('necessary', 'explorer', 'complete') for s in SHARES) + ' |')
    print('\n### Explorer at 50%: party size and focus (highest member / average)\n')
    cols = [(1, 'even'), (2, 'even'), (3, 'even'), (4, 'even'), (6, 'even'), (4, .5), (6, .4)]
    print('| Leader | ' + ' | '.join(f'{n} Pokémon' + ('' if f == 'even' else f', starter {f:.0%}') for n, f in cols) + ' |\n|---|' + '---:|' * len(cols))
    S = {c: [play('explorer', CANON, t, c[0], 50, c[1], wa) for t in TEAMS] for c in cols}
    for ld in CANON:
        print(f'| {ld.title()} | ' + ' | '.join(f'{avg([max(x[ld]) for x in S[c]]):.0f} / {avg([avg(x[ld]) for x in S[c]]):.0f}' for c in cols) + ' |')
    print('\n### Explorer at 50%, team of six: order of Chuck, Jasmine and Pryce\n')
    print('| Order | ' + ' | '.join(x.title() for x in MIDDLE + LAST) + ' |\n|---|' + '---:|' * 5)
    for o in ORDERS:
        r = [play('explorer', o, t, 6, 50, wander=wa) for t in TEAMS]
        print(f"| {', '.join(x.title() for x in o[4:7])} | " + ' | '.join(f'{avg([avg(x[ld]) for x in r]):.0f}' for ld in MIDDLE + LAST) + ' |')


if __name__ == '__main__':
    main()
