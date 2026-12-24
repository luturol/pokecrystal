#!/usr/bin/env python3
"""Phase 1.11.1: tables from the last run of the Johto battle benchmarks.

    python3 tools/qa/run.py --baseline none --only $(python3 tools/qa/run.py --list | awk '/t_johto/{print $1}')
    python3 tools/balance/bench_report.py [--trainers]

Reads the RESULT lines of tools/qa/out/logs/t_johto_*.log. --trainers lists
every ordinary trainer instead of the summary of each leg.
"""
import glob, json, os, statistics as st, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RS = [json.loads(l[7:]) for f in sorted(glob.glob(os.path.join(ROOT, 'tools/qa/out/logs/t_johto_*.log'))) for l in open(f, errors='replace') if l.startswith('RESULT ')]
ORDER = ['FALKNER', 'BUGSY', 'WHITNEY', 'MORTY', 'CHUCK', 'JASMINE', 'PRYCE', 'CLAIR', 'WILL', 'KOGA', 'BRUNO', 'KAREN', 'CHAMPION']


def rate(v): return f"{sum(bool(x['win']) for x in v)}/{len(v)}" if v else '—'


def leaders():
    L = [r for r in RS if r['kind'] == 'leader']
    cols = [('explorer 50%', 'basic'), ('explorer 50%', 'matchup'), ('necessary 50%', 'matchup'), ('explorer 0%', 'matchup'), ('explorer 25%', 'matchup'), ('explorer 100%', 'matchup'), ('alone', 'basic')]
    print('| Opponent | Level at 50% | ' + ' | '.join(c + (', simple player' if p == 'basic' and c != 'alone' else '') for c, p in cols) + ' | Fainted in wins | HP left in wins | Turns |')
    print('|---|---:|' + '---:|' * (len(cols) + 3))
    for o in ORDER:
        v = [r for r in L if r['opp'] == o]
        if not v: continue
        ref = [r for r in v if r['cfg'] == 'explorer 50%']; w = [r for r in ref if r['win']]
        cells = [rate([r for r in v if (r['cfg'], r['policy']) == c]) for c in cols]
        print(f"| {o.title()} | {st.mean(r['level'] for r in ref):.0f} | " + ' | '.join(cells) + f" | {st.mean(r['fainted'] for r in w):.1f} | {st.mean(r['hp_left'] for r in w):.0f}% | {st.mean(r['turns'] for r in ref):.0f} |")


def trainers(full):
    T = [r for r in RS if r['kind'] == 'trainer']; by = {}
    for r in T: by.setdefault((r['leg'], r['opp']), []).append(r)
    if full:
        print('| Before | Trainer | Player level | Won | HP left | Fainted | Turns |\n|---|---|---:|---:|---:|---:|---:|')
        for o in ORDER:
            for (leg, t), v in by.items():
                if leg == o: print(f"| {leg.title()} | {t} | {st.mean(r['level'] for r in v):.0f} | {rate(v)} | {st.mean(r['hp_left'] or 0 for r in v):.0f}% | {st.mean(r['fainted'] or 0 for r in v):.1f} | {st.mean(r['turns'] for r in v):.0f} |")
        return
    print('| Before | Trainers | Battles won | Battles without a faint | Median HP lost | Trainers that cost 25% HP or more | Turns (median) |\n|---|---:|---:|---:|---:|---:|---:|')
    for o in ORDER:
        v = [r for r in T if r['leg'] == o]
        if not v: continue
        hard = sum(st.mean(100 - (r['hp_left'] or 0) for r in x) >= 25 for (leg, _), x in by.items() if leg == o)
        print(f"| {o.title()} | {sum(leg == o for leg, _ in by)} | {rate(v)} | {sum(r['fainted'] == 0 for r in v) / len(v):.0%} | {st.median(100 - (r['hp_left'] or 0) for r in v):.0f}% | {hard} | {st.median(r['turns'] for r in v):.0f} |")


if __name__ == '__main__':
    if not RS: sys.exit('no results: run the t_johto suites first')
    if '--trainers' in sys.argv: trainers(True)
    else: leaders(); print(); trainers(False)
