#!/usr/bin/env python3
"""Series 1.11: a quick sample of battles against one leader (about a minute).

    python3 tools/balance/sample.py CHUCK [--share 25] [--tms]

36 battles in the emulator, 12 for each team of the progression model, with
the ROM already built. --tms teaches the team one copy of each TM a player
can have at that point of the story, and the HMs. Needs one earlier run of
tools/qa/run.py, for its start state.
"""
import argparse, collections, json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); QA = os.path.join(ROOT, 'tools', 'qa')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('leader'); ap.add_argument('--share', type=int, default=50); ap.add_argument('--tms', action='store_true')
    ap.add_argument('-j', '--jobs', type=int, default=max(1, min(12, (os.cpu_count() or 2) - 2))); a = ap.parse_args()
    py = os.path.join(QA, '.venv', 'bin', 'python'); py = py if os.path.exists(py) else sys.executable
    state = os.path.join(QA, 'out', 'current', 'start.state')
    if not os.path.exists(state): sys.exit('no start state: run tools/qa/run.py once')
    with tempfile.TemporaryDirectory() as tmp:
        def part(i):
            out = os.path.join(tmp, str(i)); os.makedirs(out); shutil.copy(state, out)
            r = subprocess.run([py, '-I', os.path.join(QA, 'tests', 't_johto_balance.py'), os.path.join(QA, 'harness'), 'sample', a.leader.upper(),
                                str(a.share), str(int(a.tms)), f'{i}/{a.jobs}'], env=dict(os.environ, QA_OUT=out), capture_output=True, text=True)
            if r.returncode: sys.exit(r.stderr[-800:])
            return [json.loads(l[7:]) for l in r.stdout.splitlines() if l.startswith('RESULT ')]
        with ThreadPoolExecutor(a.jobs) as ex: rs = [x for p in ex.map(part, range(1, a.jobs + 1)) for x in p]
    by = collections.defaultdict(list)
    for r in rs: by[r['leg']].append(r)
    for t, v in by.items(): print(f"{t:11} level {v[0]['level']:.0f}  {sum(bool(x['win']) for x in v)}/{len(v)}")
    print(f"total  {sum(bool(x['win']) for x in rs)}/{len(rs)}" + (f", {sum(x['win'] is None for x in rs)} not finished" if any(x['win'] is None for x in rs) else ''))


if __name__ == '__main__': main()
