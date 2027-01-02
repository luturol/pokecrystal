#!/usr/bin/env python3
"""Series 1.11: the Johto trainers changed in each regional phase.

    python3 tools/balance/regions.py     # rewrite docs/JOHTO_TRAINERS.md

The parties are written by hand in data/trainers/parties.asm. This file lists
which ones each phase changed; the tests and the before/after document read it.
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import johto as J
R = J.R
BEFORE = 'v1.10.0'  # the release before the overhaul

# phase: (title, [(leader, id, size of the party)], trainers)
REGIONS = {
 '1.11.3': ('New Bark Town to Violet City', [('FALKNER', 'FALKNER1', 3)],
   'YOUNGSTER JOEY1, YOUNGSTER MIKEY, BUG_CATCHER DON, BUG_CATCHER WADE1, SAGE CHOW, SAGE NICO, SAGE EDMOND, SAGE JIN, '
   'SAGE TROY, SAGE NEAL, SAGE LI, BIRD_KEEPER ROD, BIRD_KEEPER ABE'),
 '1.11.4': ('Route 32 to Azalea Town', [('BUGSY', 'BUGSY1', 4)],
   'FISHER JUSTIN, FISHER RALPH1, FISHER HENRY, YOUNGSTER ALBERT, YOUNGSTER GORDON, CAMPER ROLAND, PICNICKER LIZ1, '
   'BIRD_KEEPER PETER, HIKER DANIEL, POKEMANIAC LARRY, HIKER RUSSELL, FIREBREATHER RAY, FIREBREATHER BILL, HIKER ANTHONY2, '
   'GRUNTM GRUNTM_29, GRUNTM GRUNTM_2, GRUNTF GRUNTF_1, GRUNTM GRUNTM_1, TWINS AMYANDMAY1, TWINS AMYANDMAY2, '
   'BUG_CATCHER BUG_CATCHER_BENNY, BUG_CATCHER AL, BUG_CATCHER JOSH, '
   'RIVAL1 RIVAL1_2_CHIKORITA, RIVAL1 RIVAL1_2_CYNDAQUIL, RIVAL1 RIVAL1_2_TOTODILE'),
 '1.11.5': ('Ilex Forest to Goldenrod City', [('WHITNEY', 'WHITNEY1', 6)],
   'BUG_CATCHER WAYNE, CAMPER TODD1, YOUNGSTER SAMUEL, YOUNGSTER IAN, PICNICKER GINA1, POKEFANM BRANDON, CAMPER IVAN, '
   'CAMPER ELLIOT, PICNICKER BROOKE, PICNICKER KIM, BIRD_KEEPER BRYAN, FIREBREATHER WALT, BUG_CATCHER ARNIE1, JUGGLER IRWIN1, '
   'SCHOOLBOY JACK1, POKEFANF BEVERLY1, POKEFANM WILLIAM, LASS KRISE, SUPER_NERD ERIC, SUPER_NERD TERU, POKEMANIAC ISSAC, '
   'POKEMANIAC DONALD, PSYCHIC_T MARK, SCHOOLBOY ALAN1, LASS CARRIE, LASS BRIDGET, BEAUTY VICTORIA, BEAUTY SAMANTHA'),
 '1.11.6': ('Ecruteak City', [('MORTY', 'MORTY1', 6)],
   'TWINS ANNANDANNE1, TWINS ANNANDANNE2, PSYCHIC_T GREG, KIMONO_GIRL NAOKO, KIMONO_GIRL SAYO, KIMONO_GIRL ZUKI, KIMONO_GIRL KUNI, '
   'KIMONO_GIRL MIKI, SAGE JEFFREY, SAGE PING, MEDIUM MARTHA, MEDIUM GRACE, '
   'RIVAL1 RIVAL1_3_CHIKORITA, RIVAL1 RIVAL1_3_CYNDAQUIL, RIVAL1 RIVAL1_3_TOTODILE'),
 '1.11.7': ('Olivine City and Cianwood City', [('CHUCK', 'CHUCK1', 6), ('JASMINE', 'JASMINE1', 6)],
   'SCHOOLBOY CHAD1, LASS DANA1, BIRD_KEEPER TOBY, BEAUTY VALERIE, SAILOR HARRY, BEAUTY OLIVIA, SAILOR EUGENE, POKEFANM DEREK1, '
   'POKEFANF RUTH, PSYCHIC_T NORMAN, SAILOR HUEY1, GENTLEMAN ALFRED, SAILOR TERRELL, GENTLEMAN PRESTON, BIRD_KEEPER THEO, '
   'SAILOR KENT, LASS CONNIE1, SAILOR ERNEST, BIRD_KEEPER DENIS, SWIMMERM SIMON, SWIMMERM RANDALL, SWIMMERF ELAINE, '
   'SWIMMERF PAULA, SWIMMERM CHARLIE, SWIMMERM GEORGE, SWIMMERM BERKE, SWIMMERM KIRK, SWIMMERM MATHEW, SWIMMERF KAYLEE, '
   'SWIMMERF SUSIE, SWIMMERF DENISE, SWIMMERF KARA, SWIMMERF WENDY, BLACKBELT_T YOSHI, BLACKBELT_T LAO, BLACKBELT_T NOB, '
   'BLACKBELT_T LUNG, MYSTICALMAN EUSINE'),
 '1.11.8': ('Mahogany Town and the Rocket Base', [('PRYCE', 'PRYCE1', 6)],
   'FISHER TULLY1, POKEMANIAC SHANE, HIKER BENJAMIN, POKEMANIAC MILLER, SUPER_NERD MARKUS, '
   'CAMPER SPENCER, POKEMANIAC BEN, POKEMANIAC BRENT1, POKEMANIAC RON, FISHER MARVIN, PICNICKER TIFFANY3, FISHER ANDRE, '
   'FISHER RAYMOND, COOLTRAINERM AARON, COOLTRAINERF LOIS, GRUNTM GRUNTM_20, GRUNTM GRUNTM_21, SCIENTIST JED, GRUNTM GRUNTM_16, '
   'GRUNTM GRUNTM_17, GRUNTM GRUNTM_18, GRUNTM GRUNTM_19, EXECUTIVEF EXECUTIVEF_2, GRUNTF GRUNTF_5, GRUNTM GRUNTM_28, '
   'SCIENTIST ROSS, SCIENTIST MITCH, EXECUTIVEM EXECUTIVEM_4, SKIER ROXANNE, SKIER CLARISSA, BOARDER RONALD, BOARDER BRAD, '
   'BOARDER DOUGLAS'),
 '1.11.9': ('Radio Tower to Blackthorn City', [('CLAIR', 'CLAIR1', 6)],
   'GRUNTM GRUNTM_3, GRUNTM GRUNTM_4, GRUNTM GRUNTM_5, GRUNTM GRUNTM_6, GRUNTF GRUNTF_2, GRUNTM GRUNTM_7, GRUNTM GRUNTM_8, '
   'GRUNTM GRUNTM_9, SCIENTIST MARC, EXECUTIVEM EXECUTIVEM_3, BURGLAR DUNCAN, BURGLAR EDDIE, GRUNTM GRUNTM_13, GRUNTM GRUNTM_11, '
   'GRUNTM GRUNTM_25, GRUNTF GRUNTF_3, RIVAL1 RIVAL1_4_CHIKORITA, RIVAL1 RIVAL1_4_CYNDAQUIL, RIVAL1 RIVAL1_4_TOTODILE, '
   'GRUNTM GRUNTM_24, GRUNTM GRUNTM_14, GRUNTM GRUNTM_15, GRUNTM GRUNTM_10, EXECUTIVEM EXECUTIVEM_2, GRUNTF GRUNTF_4, '
   'SCIENTIST RICH, EXECUTIVEF EXECUTIVEF_1, EXECUTIVEM EXECUTIVEM_1, BIRD_KEEPER VANCE1, PSYCHIC_T PHIL, FISHER WILTON1, '
   'FISHER EDGAR, COOLTRAINERF CYBIL, POKEMANIAC ZACH, COOLTRAINERM ALLEN, COOLTRAINERM PAUL, COOLTRAINERM MIKE, '
   'COOLTRAINERF LOLA, COOLTRAINERM CODY, COOLTRAINERF FRAN, COOLTRAINERM DARIN, COOLTRAINERF CARA, TWINS LEAANDPIA1, '
   'BLACKBELT_T KENJI3, HIKER ERIK, HIKER MICHAEL, HIKER PARRY3, HIKER TIMOTHY, COOLTRAINERM RYAN, COOLTRAINERF KELLY, '
   'CAMPER QUENTIN, CAMPER TED, PICNICKER ERIN1, HIKER BAILEY, COOLTRAINERF IRENE, COOLTRAINERF JENN, COOLTRAINERF KATE, '
   'POKEMANIAC ANDREW, POKEMANIAC CALVIN, HIKER PHILLIP, HIKER LEONARD, COOLTRAINERM NICK, COOLTRAINERF GWEN, '
   'COOLTRAINERF EMMA, PSYCHIC_T NATHAN'),
 '1.11.10': ('Routes 26 and 27, Victory Road and the first Elite Four',
   [('WILL', 'WILL1', 5), ('KOGA', 'KOGA1', 5), ('BRUNO', 'BRUNO1', 5), ('KAREN', 'KAREN1', 5), ('CHAMPION', 'LANCE', 6)],
   'COOLTRAINERM BLAKE, COOLTRAINERM BRIAN, COOLTRAINERF REENA1, COOLTRAINERF MEGAN, PSYCHIC_T GILBERT, BIRD_KEEPER JOSE2, '
   'COOLTRAINERM JAKE, COOLTRAINERM GAVEN3, COOLTRAINERF JOYCE, COOLTRAINERF BETH1, PSYCHIC_T RICHARD, FISHER SCOTT, '
   'SUPER_NERD HUGH, BLACKBELT_T KIYO, SAGE GAKU, SAGE MASA, SAGE KOJI, '
   'RIVAL1 RIVAL1_5_CHIKORITA, RIVAL1 RIVAL1_5_CYNDAQUIL, RIVAL1 RIVAL1_5_TOTODILE'),
 '1.11.11': ("Jasmine's gym", [], 'SAILOR FERRIS, LASS MARTA, SUPER_NERD ROSWELL'),
 '1.11.12': ('Pokégear rematches', [],
   'SCHOOLBOY JACK2, SCHOOLBOY JACK3, SCHOOLBOY JACK4, SCHOOLBOY JACK5, SCHOOLBOY JACK6, SAILOR HUEY2, SAILOR HUEY3, '
   'SAILOR HUEY4, SAILOR HUEY5, COOLTRAINERM GAVEN1, COOLTRAINERM GAVEN2, COOLTRAINERM GAVEN4, COOLTRAINERF BETH2, '
   'COOLTRAINERF BETH3, COOLTRAINERF BETH4, BIRD_KEEPER JOSE1, BIRD_KEEPER JOSE3, BIRD_KEEPER JOSE4, COOLTRAINERF REENA2, '
   'COOLTRAINERF REENA3, COOLTRAINERF REENA4, YOUNGSTER JOEY2, YOUNGSTER JOEY3, YOUNGSTER JOEY4, YOUNGSTER JOEY5, '
   'YOUNGSTER JOEY6, BUG_CATCHER WADE2, BUG_CATCHER WADE3, BUG_CATCHER WADE4, BUG_CATCHER WADE5, BUG_CATCHER WADE6, '
   'FISHER RALPH2, FISHER RALPH3, FISHER RALPH4, FISHER RALPH5, FISHER RALPH6, PICNICKER LIZ2, PICNICKER LIZ3, '
   'PICNICKER LIZ4, PICNICKER LIZ5, PICNICKER LIZ6, HIKER ANTHONY1, HIKER ANTHONY3, HIKER ANTHONY4, HIKER ANTHONY5, '
   'HIKER ANTHONY6, CAMPER TODD2, CAMPER TODD3, CAMPER TODD4, CAMPER TODD5, CAMPER TODD6, PICNICKER GINA2, PICNICKER GINA3, '
   'PICNICKER GINA4, PICNICKER GINA5, PICNICKER GINA6, BUG_CATCHER ARNIE2, BUG_CATCHER ARNIE3, BUG_CATCHER ARNIE4, '
   'BUG_CATCHER ARNIE5, BUG_CATCHER ARNIE6, SCHOOLBOY ALAN2, SCHOOLBOY ALAN3, SCHOOLBOY ALAN4, SCHOOLBOY ALAN5, '
   'SCHOOLBOY ALAN6, LASS DANA2, LASS DANA3, LASS DANA4, LASS DANA5, LASS DANA6, SCHOOLBOY CHAD2, SCHOOLBOY CHAD3, '
   'SCHOOLBOY CHAD4, SCHOOLBOY CHAD5, SCHOOLBOY CHAD6, FISHER TULLY2, FISHER TULLY3, FISHER TULLY4, FISHER TULLY5, '
   'POKEMANIAC BRENT2, POKEMANIAC BRENT3, POKEMANIAC BRENT4, POKEMANIAC BRENT5, PICNICKER TIFFANY1, PICNICKER TIFFANY2, '
   'PICNICKER TIFFANY4, PICNICKER TIFFANY5, BIRD_KEEPER VANCE2, BIRD_KEEPER VANCE3, BIRD_KEEPER VANCE4, FISHER WILTON2, '
   'FISHER WILTON3, FISHER WILTON4, HIKER PARRY1, HIKER PARRY2, HIKER PARRY4, PICNICKER ERIN2, PICNICKER ERIN3, '
   'PICNICKER ERIN4'),
 '1.11.13': ('S.S. Aqua, Silver in Kanto, the Elite Four rematch, Red, and three trainers met at night or by event', [],
   'SAILOR JEFF, PICNICKER DEBRA, JUGGLER FRITZ, SAILOR GARRETT, FISHER JONAH, BLACKBELT_T WAI, SAILOR KENNETH, '
   'TEACHER SHIRLEY, SCHOOLBOY NATE, SCHOOLBOY RICKY, COOLTRAINERM SEAN, COOLTRAINERF CAROL, POKEMANIAC ETHAN, HIKER NOLAND, '
   'GENTLEMAN EDWARD, BURGLAR COREY, SAILOR STANLY, POKEFANM COLIN, TWINS MEGANDPEG1, TWINS MEGANDPEG2, PSYCHIC_T RODNEY, '
   'POKEFANM JEREMY, POKEFANF GEORGIA, SUPER_NERD SHAWN, FIREBREATHER LYLE, BUG_CATCHER KEN, BEAUTY CASSIE, GUITARIST CLYDE, '
   'POKEFANF JAIME, OFFICER KEITH, OFFICER DIRK, RIVAL2 RIVAL2_1_CHIKORITA, RIVAL2 RIVAL2_2_CHIKORITA, '
   'RIVAL2 RIVAL2_1_CYNDAQUIL, RIVAL2 RIVAL2_2_CYNDAQUIL, RIVAL2 RIVAL2_1_TOTODILE, RIVAL2 RIVAL2_2_TOTODILE, WILL WILL2, '
   'KOGA KOGA2, BRUNO BRUNO2, KAREN KAREN2, CHAMPION LANCE2, RED RED1'),
 '1.11.14': ('Found by the review: the Rocket of Route 24, Kevin on Route 25 and the Trainer House', [],
   'GRUNTM GRUNTM_31, COOLTRAINERM KEVIN, CAL CAL3'),
 '2.2': ('Silver, every other week at the Indigo Plateau', [],
   'RIVAL2 RIVAL2_3_CHIKORITA, RIVAL2 RIVAL2_3_CYNDAQUIL, RIVAL2 RIVAL2_3_TOTODILE'),
 '2.3': ('Silver in Mt. Mortar and in the Fighting Dojo, before and after his Golbat evolves', [],
   'RIVAL1 RIVAL1_6_CHIKORITA, RIVAL1 RIVAL1_6_CYNDAQUIL, RIVAL1 RIVAL1_6_TOTODILE, '
   'RIVAL2 RIVAL2_4_CHIKORITA, RIVAL2 RIVAL2_4_CYNDAQUIL, RIVAL2 RIVAL2_4_TOTODILE, '
   'RIVAL2 RIVAL2_5_CHIKORITA, RIVAL2 RIVAL2_5_CYNDAQUIL, RIVAL2 RIVAL2_5_TOTODILE'),
 '2.6': ('Green, on the roof of Celadon Mansion with 13 and with 16 badges', [],
   'GREEN GREEN1, GREEN GREEN2'),
 '2.7': ('Team Rocket in Kanto: the night engineer, the mail carrier and Silph Co.', [],
   'SCIENTIST GILES, GRUNTF GRUNTF_6, GRUNTM GRUNTM_32, EXECUTIVEF EXECUTIVEF_3'),
 '2.8': ('Team Rocket: the laboratory under Cinnabar Island and the headquarters under Celadon City', [],
   'GRUNTM GRUNTM_33, GRUNTF GRUNTF_7, SCIENTIST HUGO, GRUNTM GRUNTM_34, SCIENTIST VOSS, GRUNTM GRUNTM_35, GRUNTF GRUNTF_8, '
   'GRUNTM GRUNTM_36, GRUNTF GRUNTF_9, EXECUTIVEF EXECUTIVEF_4, EXECUTIVEM EXECUTIVEM_5'),
 '2.9': ('Giovanni, in his office under Celadon City', [],
   'GIOVANNI GIOVANNI1'),
 '2.10': ('New Island: the ones who got a letter, and the scientists', [],
   'COOLTRAINERM GAVIN, COOLTRAINERF NAOMI, PSYCHIC_T ELIAS, SCIENTIST NOLAN, SCIENTIST IVOR, SCIENTIST MERCER'),
 '2.11': ('New Island: the six copies', [],
   'MEWTWO_COPIES COPIES1'),
 '2.12': ("Silver's last battle, with 16 badges: Magneton and Umbreon take turns", [],
   'RIVAL2 RIVAL2_6_CHIKORITA, RIVAL2 RIVAL2_6_CYNDAQUIL, RIVAL2 RIVAL2_6_TOTODILE, '
   'RIVAL2 RIVAL2_7_CHIKORITA, RIVAL2 RIVAL2_7_CYNDAQUIL, RIVAL2 RIVAL2_7_TOTODILE'),
 '2.14': ('The Trine Isles: James, in Olivine City, and Meridian', [],
   'SAILOR JAMES2, AGENT MARLO, AGENT AMOS, AGENT COLE, AGENT BRAM, AGENT OTTO, AGENT JORN, AGENT REED, AGENT PIKE, MERIDIAN_BOSS VESPER'),
}


def leaders(phase): return [(c, i) for c, i, _ in REGIONS[phase][1]]
def trainers(phase): return [tuple(x.split()) for x in REGIONS[phase][2].split(', ')] + leaders(phase)
def key(t): return t[0], J.IDS[t[0]].index(t[1]) + 1
def all_keys(): return {key(t) for p in REGIONS for t in trainers(p)}


def parse(src):
    """{(class, number): (name, [(level, species, item or None, moves or None)])}"""
    out = {}
    for c, n, name, kind, body in re.findall(r'\t; (\w+) \((\d+)\)\n\tdb "([^"]*)@", TRAINERTYPE_(\w+)\n(.*?)\tdb -1', src, re.S):
        mons = []
        for l in re.findall(r'^\tdb\s+([^;\n]+)', body, re.M):
            a = [x.strip() for x in l.split(',')]
            it = a[2] if 'ITEM' in kind and a[2] != 'NO_ITEM' else None
            mons.append((int(a[0]), a[1], it, [m for m in a[-4:] if m != 'NO_MOVE'] if 'MOVES' in kind else None))
        out[c, int(n)] = (name, mons)
    return out


def current(): return parse(open(os.path.join(R.ROOT, 'data/trainers/parties.asm')).read())
def before(): return parse(subprocess.run(['git', 'show', f'{BEFORE}:data/trainers/parties.asm'], cwd=R.ROOT, capture_output=True, text=True, check=True).stdout)


def known(sp, level):
    """Every move the Pokemon can have at this level: by level (earlier forms included), TM, HM or tutor."""
    return R.legal_moves(sp, level)


RECOVERY = {'RECOVER', 'SOFTBOILED', 'MILK_DRINK', 'MOONLIGHT', 'SYNTHESIS', 'MORNING_SUN'}
FULL_AI = {c for c, body in zip(list(J.IDS)[1:], re.findall(r'(?<=\n)\tdw (AI_[^\n]*|NO_AI)', open(os.path.join(R.ROOT, 'data/trainers/attributes.asm')).read())) if 'AI_SMART' in body}
# Pokemon left in an earlier form on purpose
YOUNG = {('FISHER', 'RAYMOND'): 'his row of Magikarp', ('BUG_CATCHER', 'WADE1'): 'Kakuna could not attack',
         ('LASS', 'MARTA'): 'she talks about Scyther', ('SAILOR', 'FERRIS'): 'he talks about Onix', ('RED', 'RED1'): 'his Pikachu',
         ('PICNICKER', 'TIFFANY3'): 'her Clefairy is part of her calls', ('PICNICKER', 'TIFFANY1'): 'the same', ('PICNICKER', 'TIFFANY2'): 'the same'}


def later_form(sp, level, t):
    """The form this Pokemon should have at this level (Phase 1.11.13.1), if it has not evolved.

    By level when it has one; with a stone, an item or friendship from level 36 (Golbat from 48).
    Silver keeps Golbat until Indigo Plateau: its evolution belongs to Phase 2.2."""
    ev = R.EVOS.get(sp, [])
    if t in YOUNG or sp == 'GOLBAT' and t[0].startswith('RIVAL') or sp == 'PIKACHU' and t[0] == 'MEWTWO_COPIES': return None
    lv = [e for e in ev if e[0] == 'EVOLVE_LEVEL']
    if lv: return lv[0][2] if level >= int(lv[0][1]) else None
    return ev[0][2] if ev and level >= (48 if sp == 'GOLBAT' else 36) else None


def problems(t):
    """Rule violations of one trainer's current party."""
    name, mons = current()[key(t)]; out = []
    if not 1 <= len(mons) <= 6: out.append(f'{len(mons)} Pokemon')
    for lv, sp, it, mv in mons:
        if mv is not None:
            if not mv: out.append(f'{sp} has no move')
            if len(set(mv)) < len(mv): out.append(f'{sp} repeats a move')
            if t[0] not in FULL_AI and set(mv) & RECOVERY: out.append(f'{sp} has a recovery move, which this class uses at any HP')
            # the Elite Four had Rock Slide, a TM only in Generation I, from the start
            kept = {m for _, s, _, x in before().get(key(t), ('', []))[1] if s == sp for m in x or []}
            bad = [m for m in mv if m not in known(sp, lv) and m not in kept]
            if bad: out.append(f'{sp} {lv} cannot know {bad}')
        natural = mv if mv is not None else [m for l, m in R.LEARN[sp] if l <= lv]
        if 'THIEF' in natural: out.append(f'{sp} has Thief, which takes the player\'s item for good')
        if sp != 'DITTO' and not any(R.MOVES[m]['power'] > 0 for m in natural): out.append(f'{sp} {lv} cannot attack')
        up = later_form(sp, lv, t)
        if up: out.append(f'{sp} {lv} should be {up}')
        pre = R.PRE.get(sp)
        if any(e[0] == 'EVOLVE_LEVEL' and e[2] == sp and lv < int(e[1]) for e in R.EVOS.get(pre, [])) and t not in EARLY: out.append(f'{sp} {lv} is evolved too early')
    if len(mons) > 1 and len({m[1] for m in mons}) < len(mons) and t not in THEMED: out.append('repeated species')
    return out


EARLY = {('FALKNER', 'FALKNER1'),  # Pidgeotto was his ace at level 9 in the original game
         ('MORTY', 'MORTY1')}      # and Gengar, Morty's at level 25
# Trainers whose repeated species are on purpose: rows of Magikarp, Rattata and Geodude,
# twins, and Lance's Dragonite
THEMED = {('FISHER', 'RAYMOND'), ('GRUNTM', 'GRUNTM_5'), ('COOLTRAINERM', 'PAUL'), ('HIKER', 'BAILEY'), ('TWINS', 'LEAANDPIA1'), ('CHAMPION', 'LANCE'), ('CHAMPION', 'LANCE2')}


def text(mons):
    f = lambda s: R.name(s)
    return '<br>'.join(f'{f(sp)} {lv}' + (f' @ {f(it)}' if it else '') + (': ' + ', '.join(f(m) for m in mv) if mv else '') for lv, sp, it, mv in mons)


def exp(mons): return sum(R.BASE[sp]['exp'] * lv // 7 * 3 // 2 for lv, sp, *_ in mons)


def document():
    old, new = before(), current()
    out = ['# Johto trainers (series 1.11)', '', 'Generated by [tools/balance/regions.py](../tools/balance/regions.py); do not edit by hand. Trainers',
           f'before ({BEFORE[1:]}) and after each regional phase of the [Johto difficulty overhaul](JOHTO_DIFFICULTY.md).',
           'Pokémon without listed moves know the last four they learn by level. Experience is what one Pokémon',
           'gets for beating the whole party alone.', '']
    for p in REGIONS:
        a, b = sum(exp(old[key(t)][1]) for t in trainers(p) if key(t) in old), sum(exp(new[key(t)][1]) for t in trainers(p))
        out += [f'## Phase {p} — {REGIONS[p][0]}', '', f'Experience of these trainers together: {a:,} → {b:,}.', '', '| Trainer | Before | After | Experience |', '|---|---|---|---:|']
        for t in trainers(p):
            o, n = old.get(key(t), ('', [])), new[key(t)]   # parties added by the phase have none before
            who = 'Silver' if t[0].startswith('RIVAL') else R.name(n[0]) if t in leaders(p) else 'Rocket Grunt' if t[0].startswith('GRUNT') else f'{R.name(t[0])} {R.name(n[0])}'
            was = text(o[1]) or 'New'
            out.append(f'| {who} | {was} | {text(n[1])} | {exp(o[1]):,} → {exp(n[1]):,} |')
        out.append('')
    return '\n'.join(out)


if __name__ == '__main__':
    open(os.path.join(R.ROOT, 'docs', 'JOHTO_TRAINERS.md'), 'w').write(document())
    for p in REGIONS:
        for t in trainers(p):
            for x in problems(t): print(p, *t, x)
