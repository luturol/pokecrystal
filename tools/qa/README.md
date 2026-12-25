# Emulator regression suite

Scripted tests that play this fork in the [PyBoy](https://github.com/Baekalfen/PyBoy)
emulator and check every feature and bug fix since Phase 1: species and
legendary events, evolutions, shops, friendship, the P0/P1/P2 fixes, shiny
rates, and save compatibility with the previous release.

## Setup (once)

Python 3.9 or newer with PyBoy and Pillow (for screenshots). The runner looks for `tools/qa/.venv` first:

```bash
python3 -m venv tools/qa/.venv
```

```bash
tools/qa/.venv/bin/pip install pyboy pillow
```

Another Python can be used with `--python` or the `QA_PYTHON` variable.
Tested with PyBoy 2.9.0.

## Running

From the repository root:

```bash
python3 tools/qa/run.py
```

This builds the ROM, boots it to the overworld, builds the baseline ROM (the
latest git tag, including `HEAD` when the working tree has uncommitted changes; `HEAD` or `HEAD~1` when there is no tag), and runs every
suite in parallel. It takes about 10 minutes on a 12-core machine. The exit
code is 0 only if every suite passes.

| Option | Use |
|---|---|
| `--list` | List the suites. |
| `--only t_shiny1 t_ai` | Run some suites only. |
| `--slow` | Also run the slow suites, the battle benchmarks (`t_balance`, `t_johto_*`) and every trainer fought once (`t_all_trainers`). About 15 minutes on a 15-core Mac. |
| `--no-build` | Test the `pokecrystal.gbc` already built. |
| `--baseline v1.8.0` | Release whose battery saves must keep working. `none` skips the save upgrade suites. |
| `--samples 5000` | Pokémon generated per shiny context (default 20,000). |
| `-j 4` | Suites run at the same time. |

Results go to `tools/qa/out/` (ignored by git): `report.md`, one log per
suite in `logs/`, and per-suite folders with states and screenshots. Built
baselines are kept in `out/baseline/<commit>` and reused.

## What a suite is

A script in `tests/` that is run as
`python -I tests/<suite>.py harness/ [arguments]`. It prints one line per
check, `PASS <name> | <details>` or `FAIL <name> | <details>`, through
`check()` in `harness/lib.py`. A suite passes when it exits normally, prints
at least one `PASS` and no `FAIL`. A suite that cannot run prints `SKIP`.

The runner sets:

| Variable | Meaning |
|---|---|
| `QA_ROM`, `QA_SYM` | ROM and symbol file under test |
| `QA_ROOT` | Repository root (for constants) |
| `QA_OUT` | The suite's own output folder; it contains `start.state` |
| `QA_BASE_ROM`, `QA_BASE_STATE` | Baseline ROM and its booted state, for save tests |

Besides the suites, the runner compares the WRAM, SRAM and HRAM symbols of
the baseline and the current build (`ram_layout`): none may move, as the save
compatibility policy in `CLAUDE.md` requires.

## Harness

| File | Contents |
|---|---|
| `harness/lib.py` | Symbols, constants (maps, events, items, species), RAM access, buttons, warps, `check()` |
| `harness/bag.py`, `catch.py`, `jlib.py`, `capture_lib.py` | Screen text, Bag, Master Ball, party setup, wild battles, ball throws |
| `harness/bench.py` | Battle benchmarks: any trainer against a legitimate team (`t_johto_*`; tables with `tools/balance/bench_report.py`) |
| `harness/aichoice.py` | How often a trainer class picks each move in a prepared battle |
| `harness/callharness.py` | Calls a routine directly with prepared registers and RAM, and reads them when it returns |
| `harness/respawn.py`, `saves.py`, `stats_screen.py`, `battlelvl_setup.py` | Helpers shared by several suites |
| `harness/boot.py` | Boots a ROM from power-on to the player's room |

Tips learned the hard way:

- PyBoy hooks work on ROM addresses only, not WRAM.
- Do not move the program counter while an interrupt may be running; to call
  routines many times, let the CPU idle in a loop in WRAM and start each call
  from there (see `tests/t_shiny.py`).
- Reads of WRAM bank 1 addresses during battle animations may see another
  bank; loops should not wait on `wBattleMode` alone.
- Emulator states are tied to one build. The runner boots each build fresh;
  never reuse a state across builds.

## Adding a test

Write `tests/t_<name>.py`, start it with
`import sys;sys.path.insert(0,sys.argv[1])` and `from jlib import *` (or
another harness module), report with `check()`, and add it to `SUITES` in
`run.py`. Test a fix on the build before and after it: the check must fail
before and pass after.
