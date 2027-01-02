#!/usr/bin/env python3
"""Run the emulator regression suite of this fork.

    python3 tools/qa/run.py                 # build, then run every suite
    python3 tools/qa/run.py --only t_shiny  # some suites only
    python3 tools/qa/run.py --list          # list the suites

See tools/qa/README.md. Needs PyBoy in the Python used for the tests
(tools/qa/.venv by default). The runner itself only uses the standard library.
"""
import argparse, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

QA = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(QA, '..', '..'))
HARNESS = os.path.join(QA, 'harness')
TESTS = os.path.join(QA, 'tests')

# Shiny contexts, sampled in four groups so they run in parallel.
SHINY_GROUPS = [
    'wild_pidgey,wild_bulbasaur,wild_fish_magikarp,wild_tree_aipom,wild_contest_scyther,static_snorlax,wild_larvitar,wild_chansey',
    'wild_togepi,wild_tyrogue,wild_copy_charizard',
    'legend_suicune,legend_hooh,legend_mewtwo,legend_celebi,roaming_init',
    'gift_eevee,starter_chikorita,gift_box_eevee,oddegg,red_gyarados',
    'breed_ditto_pidgey,breed_shinyditto_pidgey,breed_pidgey_shinyfather',
]

# name: (script, extra arguments, area)
SUITES = {
    't_caves':          ('t_caves.py', [], 'Phase 1.4 Seafoam Islands and Cerulean Cave warps'),
    't_cave_events':    ('t_cave_events.py', [], 'Phase 1.4 cave items, encounters, Articuno and Mewtwo'),
    't_current':        ('t_current.py', [], 'Phase 1.4 Seafoam currents'),
    't_surf':           ('t_surf.py', [], 'Phase 1.4 Cerulean Cave entrance'),
    't_respawn':        ('t_respawn.py', [], 'Phase 1 Zapdos and Moltres stay until caught'),
    't_zap_legacy':     ('t_zap_legacy.py', [], 'Phase 1.6 Zapdos restored for old saves'),
    't_kurt':           ('t_kurt.py', [], 'Phase 1 GS Ball, Kurt and Celebi'),
    't_mew':            ('t_mew.py', [], 'Phase 1.6 Mew event'),
    't_hooh':           ('t_hooh.py', [], 'Phase 1.7 Rainbow Wing and Ho-Oh'),
    't_lugia':          ('t_lugia.py', [], 'Phase 1.7 Silver Wing quest and Lugia'),
    't_suicune':        ('t_suicune.py', [], 'Phase 1.7 Suicune'),
    't_roam':           ('t_roam.py', [], 'Phase 1.7 roaming beasts'),
    't_jsave':          ('t_jsave.py', [], 'Phase 1.7 legendaries survive saving'),
    't_evo':            ('t_evo.py', [], 'Phase 1.3 evolutions'),
    't_battlelvl2':     ('t_battlelvl2.py', [], 'Phase 1.3 level evolution in battle'),
    't_shop':           ('t_shop.py', [], 'Phase 1.3 evolution shop'),
    't_haircut':        ('t_haircut.py', [], 'Phase 1.5 Haircut Brothers'),
    't_soothe':         ('t_soothe.py', [], 'Phase 1.5 Soothe Bell'),
    't_friend_screen':  ('t_friend_screen.py', [], 'Phase 1.5 friendship on the stats screen'),
    't_p0a':            ('t_p0a.py', [], 'P0 engine stability (in game)'),
    't_p0b':            ('t_p0b.py', [], 'P0 script stack and sprite list'),
    't_p0c':            ('t_p0c.py', [], 'P0 surf, object masks, animations, experience'),
    't_cap2':           ('t_cap2.py', [], 'P1 capture'),
    't_bat2':           ('t_bat2.py', [], 'P1 battle'),
    't_eff100':         ('t_eff100.py', [], 'P1 effect chance'),
    't_held':           ('t_held.py', [], 'P1 held items'),
    't_realistic':      ('t_realistic.py', [], "P1 Day-Care and King's Rock in real play"),
    't_ai':             ('t_ai.py', [], 'P2 trainer AI'),
    't_vis':            ('t_vis.py', [], 'P2 visual and audio'),
    't_wild_johto':     ('t_wild_johto.py', [], 'Phases 1.7.1-1.7.2 extra Johto wild encounters and baby Pokemon'),
    't_kanto_trainers': ('t_kanto_trainers.py', [], 'Phase 1.8.1 Kanto route trainers'),
    't_kanto_gyms': ('t_kanto_gyms.py', [], 'Phase 1.8.2 Kanto gyms'),
    't_elite_four':     ('t_elite_four.py', [], 'Phase 1.8.3 Elite Four rematch with 16 badges'),
    't_party_exp':      ('t_party_exp.py', [], 'Phase 1.9.1 party-wide experience'),
    't_type_tags1':     ('t_type_tags.py', ['1'], 'Phase 1.10.1 type tags: types, levels, status, attacks'),
    't_type_tags2':     ('t_type_tags.py', ['2'], 'Phase 1.10.1 type tags: menus, switching, capture'),
    't_type_tags3':     ('t_type_tags.py', ['3'], 'Phase 1.10.1 type tags: trainer battles'),
    't_type_tags4':     ('t_type_tags.py', ['4'], 'Phase 1.10.1 type tags: the TYPE TAGS option, saves'),
    't_roam_shiny':     ('t_roam_shiny.py', [], 'Phase 1.8 roaming shininess persists'),
    't_saves':          ('t_saves.py', [], 'Saves: baseline upgrade, corruption, power cut'),
    't_compat_shiny':   ('t_compat_shiny.py', [], 'Saves: DVs, Eggs and roamers after an upgrade'),
}
for i in range(1, 6):
    SUITES[f't_dex_types{i}'] = ('t_dex_types.py', [str(i)], 'Phase 1.10.2 types in the Pokedex: ' + ('other screens' if i == 5 else f'Pokemon, part {i} of 4'))
# Slow suites run only with --slow or when named with --only.
SLOW = {'t_balance'}
SUITES['t_balance'] = ('t_balance.py', ['', '1'], 'Phase 1.8.4 gameplay balance: real battles with legitimate teams (slow)')
for i in ('CHERRYGROVE', 'AZALEA', 'BURNED_TOWER', 'UNDERGROUND', 'VICTORY_ROAD', 'MT_MOON', 'INDIGO', 'MT_MORTAR', 'DOJO', 'OTHERS'):
    SUITES[f't_rival_{i.lower()}'] = ('t_rival.py', [i], 'Phase 2.2 the rival remembers: greetings, gloating, after a loss')
for i in ('BARN', 'MAHOGANY', 'UNDERGROUND', 'CELADON', 'WINDOWS'):
    SUITES[f't_rival_scene_{i.lower()}'] = ('t_rival_scenes.py', [i], 'Phase 2.3 the rival between the battles: scenes, and when he is there')
for i in (['ILEX'], ['PEWTER'], ['WINDOWS'], ['TALK', '1'], ['TALK', '2']):
    SUITES['t_teddiursa_' + ''.join(i).lower()] = ('t_teddiursa.py', i, 'Phase 2.4 the Teddiursa that the rival abandons: offers, and what he says')
for i in ('PEOPLE1', 'PEOPLE2', 'BLUE'):
    SUITES[f't_memories_{i.lower()}'] = ('t_memories.py', [i], 'Phase 2.5 Blue after his badge, and what Kanto remembers of Red')
for i in ('SILPH', 'ROOF', 'BATTLE', 'COLORS'):
    SUITES[f't_green_{i.lower()}'] = ('t_green.py', [i], 'Phase 2.6 Green: her two meetings and her battle')
for i in ('ORDER1', 'ORDER2', 'ORDER3', 'LOSE', 'GATES'):
    SUITES[f't_rockets_{i.lower()}'] = ('t_rockets.py', [i], 'Phase 2.7 the investigation of Team Rocket, in every order')
for i in ('MAPS', 'LAB', 'BASE', 'LOSE', 'EXITS', 'GATES'):
    SUITES[f't_headquarters_{i.lower()}'] = ('t_headquarters.py', [i], 'Phase 2.8 the laboratory and the headquarters of Team Rocket')
for i in ('STORY', 'LOSE', 'VERSIONS1', 'VERSIONS2', 'COLORS', 'GATES'):
    SUITES[f't_giovanni_{i.lower()}'] = ('t_giovanni.py', [i], 'Phase 2.9 Giovanni: Tohjo Falls, his office with the rival, and the battle')
for i in ('MAPS', 'STORY', 'LOSE', 'EXITS', 'MAP', 'GATES'):
    SUITES[f't_new_island_{i.lower()}'] = ('t_new_island.py', [i], 'Phase 2.10 New Island: the maps, the story, the exits and the map of the Pokegear')
for i in ('WILD', 'CATCH1', 'CATCH2', 'BOX', 'SAVE'):
    SUITES[f't_copies_{i.lower()}'] = ('t_copies.py', [i], 'Phase 2.11 the copies in the wild: where, caught, pictures, shiny, PC and save')
for i in ('FORM', 'NORMAL', 'PICS', 'STORY', 'LOSE', 'GATES'):
    SUITES[f't_arena_{i.lower()}'] = ('t_arena.py', [i], 'Phase 2.11 the arena: Armored Mewtwo, the copies, and the normal Mewtwo')
for i in ('DATA', 'PLACES1', 'PLACES2', 'WAY', 'STARTERS', 'DAYS', 'STORIES1', 'STORIES2', 'TEDDIURSA', 'SAVE'):
    SUITES[f't_last_battle_{i.lower()}'] = ('t_last_battle.py', [i], 'Phase 2.12 the last battle with the rival, with 16 badges')
for i in ('MAPS', 'PUZZLES', 'STORY1', 'STORY2', 'TEAMS', 'WILD', 'RULES', 'GATES', 'SAVE'):
    SUITES[f't_trine_isles_{i.lower()}'] = ('t_trine_isles.py', [i], 'Phase 2.14 the Trine Isles: the maps, the puzzles, the story, Meridian, the wild Pokemon and the saves')
SUITES['t_map_space'] = ('t_map_space.py', [], 'Phase 2.1 map headers and attributes, room for new maps')
for i in (1, 2):
    SUITES[f't_rivals_mon{i}'] = ('t_rivals_mon.py', [str(i)], 'Phase 2.1 the abandoned Pokemon: gift, party, PC, Day-Care, save (1), battles with the rival (2)')
SUITES['t_title'] = ('t_title.py', [], "'COMPLETE DEX' on the title screen")
SUITES['t_trainer_data'] = ('t_trainer_data.py', [], 'Phase 1.11.2 every trainer party, name and phone caller is read')
SUITES['t_ai_strategy'] = ('t_ai_strategy.py', [], 'Phase 1.11.2 trainer AI: type advantage, strategies of the Gym Leaders')
SUITES['t_johto_trainers'] = ('t_johto_trainers.py', [], 'Series 1.11 rebalanced Johto trainers: rules, levels, leaders in game')
SUITES['t_olivine_gym'] = ('t_olivine_gym.py', [], "Phase 1.11.11 trainers of Jasmine's gym, saves made inside it")
SUITES['t_rematches'] = ('t_rematches.py', ['data'], 'Phase 1.11.12 Pokegear rematches: scripts, teams and levels')
for i in range(1, 5): SUITES[f't_rematches{i}'] = ('t_rematches.py', [f'{i}/4'], f'Phase 1.11.12 Pokegear rematches in the game, part {i} of 4')
SUITES['t_save_scripts'] = ('t_save_scripts.py', [], 'P0-005 people of the map where an older save was made')
for _m in ('kanto', 'league', 'others', 'people'): SUITES[f't_dialogue_{_m}'] = ('t_dialogue.py', [_m], f'Phase 1.12.1 words that react to the player: {_m}')
SUITES['t_johto_play'] = ('t_johto_balance.py', ['playthrough'], 'Phase 1.11.1 progression model against the game, reported playthrough')
for g in ('FALKNER', 'BUGSY', 'WHITNEY', 'MORTY', 'CHUCK', 'JASMINE', 'PRYCE', 'CLAIR', 'WILL', 'KOGA', 'BRUNO', 'KAREN', 'CHAMPION'):
    for i in range(1, 5):
        n = f't_johto_{g.lower()}{i}'; SLOW.add(n)
        SUITES[n] = ('t_johto_balance.py', ['leader', g, f'{i}/4'], f'Phase 1.11.1 benchmark: {g.title()}, part {i} of 4 (slow)')
for i in range(1, 21):
    n = f't_johto_trainers{i}'; SLOW.add(n)
    SUITES[n] = ('t_johto_balance.py', ['trainers', f'{i}/20'], f'Phase 1.11.1 benchmark: Johto trainers, part {i} of 20 (slow)')
for i in range(1, 27):
    n = f't_all_trainers{i}'; SLOW.add(n)
    SUITES[n] = ('t_all_trainers.py', [f'{i}/26'], f'Phase 1.11.14 every trainer of the maps fought once, part {i} of 26 (slow)')
for i, g in enumerate(SHINY_GROUPS, 1):
    SUITES[f't_shiny{i}'] = ('t_shiny.py', [g, 'N', str(i)], 'Phase 1.8 shiny rates')


def sh(cmd, cwd, log=None, env=None):
    with open(log, 'w') if log else open(os.devnull, 'w') as f:
        return subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, env=env).returncode


def build(src, log):
    if sh(['make', 'crystal', '-j8'], src, log) != 0:
        sys.exit(f'build failed, see {log}')


def boot(py, rom, sym, root, out):
    """Boot a ROM to the overworld and keep the state in out/start.state."""
    os.makedirs(out, exist_ok=True)
    env = dict(os.environ, QA_ROM=rom, QA_SYM=sym, QA_ROOT=root, QA_OUT=out, QA_SUFFIX='')
    log = os.path.join(out, 'boot.log')
    if sh([py, '-I', os.path.join(HARNESS, 'boot.py'), HARNESS], QA, log, env) != 0 or \
            not os.path.exists(os.path.join(out, 'start.state')):
        sys.exit(f'boot failed, see {log}')
    return os.path.join(out, 'start.state')


def resolve_baseline(ref):
    def git(*a):
        return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True)
    if ref == 'none':
        return None
    if ref == 'auto':
        # uncommitted changes: the release to stay compatible with may be HEAD itself
        dirty = git('status', '--porcelain', '--untracked-files=no').stdout.strip()
        r = git('describe', '--tags', '--abbrev=0', 'HEAD' if dirty else 'HEAD^')
        ref = r.stdout.strip() if r.returncode == 0 else ('HEAD' if dirty else 'HEAD~1')
    r = git('rev-parse', '--short', ref)
    if r.returncode != 0:
        sys.exit(f'unknown baseline {ref}')
    return ref, r.stdout.strip()


def build_baseline(ref, sha, out):
    """Build the ROM of a past commit in out/baseline/<sha> (kept as a cache)."""
    d = os.path.join(out, 'baseline', sha)
    rom = os.path.join(d, 'src', 'pokecrystal.gbc')
    if not os.path.exists(rom):
        shutil.rmtree(d, ignore_errors=True); os.makedirs(os.path.join(d, 'src'))
        subprocess.run(f'git archive {sha} | tar -x -C "{d}/src"', shell=True, cwd=ROOT, check=True)
        build(os.path.join(d, 'src'), os.path.join(d, 'build.log'))
    return d, rom, rom[:-3] + 'sym'


def ram_symbols(path):
    d = {}
    for l in open(path):
        m = re.match(r'([0-9a-f]+):([0-9a-f]+) (\S+)', l)
        if m and int(m.group(2), 16) >= 0x8000:
            d[m.group(3)] = (int(m.group(1), 16), int(m.group(2), 16))
    return d


def run_suite(py, name, out, env_base, samples, timeout):
    script, args, _ = SUITES[name]
    tout = os.path.join(out, 'current', name)
    shutil.rmtree(tout, ignore_errors=True); os.makedirs(tout)
    shutil.copy(os.path.join(out, 'current', 'start.state'), tout)
    args = [samples if a == 'N' else a for a in args]
    env = dict(env_base, QA_OUT=tout)
    log = os.path.join(out, 'logs', name + '.log')
    t = time.time()
    try:
        with open(log, 'w') as f:
            rc = subprocess.run([py, '-I', os.path.join(TESTS, script), HARNESS, *args], cwd=QA,
                                stdout=f, stderr=subprocess.STDOUT, env=env, timeout=timeout).returncode
    except subprocess.TimeoutExpired:
        rc = 'timeout'
    text = open(log, errors='replace').read()
    passes = [l for l in text.splitlines() if l.startswith('PASS ')]
    fails = [l for l in text.splitlines() if l.startswith('FAIL ')]
    if re.search(r'^SKIP', text, re.M) and not fails and not passes and rc == 0:
        status = 'SKIP'
    elif rc == 0 and passes and not fails:
        status = 'PASS'
    else:
        status = 'FAIL'
        if rc != 0: fails.append(f'exit {rc}' + (' (Traceback in log)' if 'Traceback' in text else ''))
        if not passes and not fails: fails.append('no checks ran')
    return name, status, len(passes), fails, time.time() - t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--only', nargs='+', metavar='SUITE', help='run these suites only')
    ap.add_argument('--list', action='store_true', help='list the suites and exit')
    ap.add_argument('--no-build', action='store_true', help='test the pokecrystal.gbc already built')
    ap.add_argument('--slow', action='store_true', help='also run the slow suites (battle benchmarks: t_balance, t_johto_*)')
    ap.add_argument('--baseline', default='auto',
                    help='git ref of the release whose saves must keep working (default: latest tag, '
                         'including HEAD when the tree has uncommitted changes; "none" skips the save suites)')
    ap.add_argument('--samples', default='20000', help='Pokemon generated per shiny context (default 20000)')
    ap.add_argument('-j', '--jobs', type=int, default=max(1, (os.cpu_count() or 2) - 2))
    ap.add_argument('--timeout', type=int, default=1800, help='seconds per suite')
    ap.add_argument('--python', default=os.environ.get('QA_PYTHON') or
                    (os.path.join(QA, '.venv', 'bin', 'python') if os.path.exists(os.path.join(QA, '.venv')) else sys.executable))
    ap.add_argument('--out', default=os.path.join(QA, 'out'))
    a = ap.parse_args()
    if a.list:
        for n, (_, _, area) in SUITES.items(): print(f'{n:18} {area}' + ('  [slow]' if n in SLOW else ''))
        return 0
    names = a.only or [n for n in SUITES if a.slow or n not in SLOW]
    for n in names:
        if n not in SUITES: sys.exit(f'unknown suite {n} (see --list)')
    if subprocess.run([a.python, '-c', 'import pyboy'], capture_output=True).returncode != 0:
        sys.exit(f'{a.python} has no PyBoy; see tools/qa/README.md')
    os.makedirs(os.path.join(a.out, 'logs'), exist_ok=True)
    t0 = time.time()

    print('build ...', flush=True)
    if not a.no_build:
        build(ROOT, os.path.join(a.out, 'logs', 'build.log'))
    cur = os.path.join(a.out, 'current'); os.makedirs(os.path.join(cur, 'rom'), exist_ok=True)
    rom, sym = os.path.join(cur, 'rom', 'pokecrystal.gbc'), os.path.join(cur, 'rom', 'pokecrystal.sym')
    shutil.copy(os.path.join(ROOT, 'pokecrystal.gbc'), rom); shutil.copy(os.path.join(ROOT, 'pokecrystal.sym'), sym)
    print('boot ...', flush=True)
    boot(a.python, rom, sym, ROOT, cur)
    env = dict(os.environ, QA_ROM=rom, QA_SYM=sym, QA_ROOT=ROOT, QA_SUFFIX='')

    results = []
    base = resolve_baseline(a.baseline)
    if base:
        ref, sha = base
        print(f'baseline {ref} ({sha}) ...', flush=True)
        bdir, brom, bsym = build_baseline(ref, sha, a.out)
        bstate = boot(a.python, brom, bsym, os.path.join(bdir, 'src'), bdir)
        env.update(QA_BASE_ROM=brom, QA_BASE_STATE=bstate)
        old, new = ram_symbols(bsym), ram_symbols(sym)
        moved = [k for k in old if new.get(k) != old[k]]
        added = [k for k in new if k not in old]
        results.append(('ram_layout', 'FAIL' if moved else 'PASS', len(old) - len(moved),
                        [f'moved or removed: {", ".join(moved[:10])}'] if moved else [], 0))
        print(f'  RAM/SRAM symbols vs {ref}: {len(old)} compared, {len(moved)} moved, {len(added)} added', flush=True)
    else:
        print('baseline: none (save upgrade suites skipped)', flush=True)

    print(f'running {len(names)} suites, {a.jobs} at a time ...', flush=True)
    with ThreadPoolExecutor(a.jobs) as ex:
        futs = [ex.submit(run_suite, a.python, n, a.out, env, a.samples, a.timeout) for n in names]
        for f in futs:
            r = f.result(); results.append(r)
            print(f'  {r[1]:4} {r[0]:18} {r[2]:3} checks {r[4]:5.0f}s' + (f'  {r[3][0]}' if r[3] else ''), flush=True)

    bad = [r for r in results if r[1] == 'FAIL']
    lines = ['# QA report', '', f'- Commit: {subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()}'
             + (' (uncommitted changes)' if subprocess.run(['git', 'status', '--porcelain', '--untracked-files=no'], cwd=ROOT, capture_output=True, text=True).stdout.strip() else ''),
             f'- Baseline: {base[0] + " (" + base[1] + ")" if base else "none"}',
             f'- Time: {time.time() - t0:.0f}s', '',
             '| Suite | Area | Result | Checks | Failures |', '|---|---|---|---:|---|']
    for n, st, k, fails, _ in results:
        area = SUITES[n][2] if n in SUITES else 'RAM/SRAM symbols unchanged since the baseline'
        lines.append(f'| {n} | {area} | {st} | {k} | {"<br>".join(x.replace("|", "/") for x in fails)} |')
    open(os.path.join(a.out, 'report.md'), 'w').write('\n'.join(lines) + '\n')
    print(f'\n{len(results) - len(bad)} passed or skipped, {len(bad)} failed, {time.time() - t0:.0f}s. '
          f'Report: {os.path.relpath(os.path.join(a.out, "report.md"), ROOT)}; logs in {os.path.relpath(os.path.join(a.out, "logs"), ROOT)}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
