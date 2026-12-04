#!/usr/bin/env python3
"""Build the release files of this fork in release/.

    python3 tools/release/make_release.py

Writes, for the version in VERSION:
  release/pokecrystal-complete-dex-v<version>.ips   patch for Pokemon Crystal (UE) v1.0
  release/pokecrystal-complete-dex-v<version>.gbc   patched ROM, for your own use
  release/SHA1SUMS-v<version>.txt                    checksums of the base ROM, patch and result

The base ROM is built from the pret/pokecrystal revision this fork started
from, and must match the official v1.0 SHA-1. The patch is checked by
applying it to that ROM. Uses the standard library and make only.
"""
import hashlib, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
UPSTREAM_BASE = '96e5274b5'  # fork base, see README.md
BASE_SHA1 = 'f4cd194bdee0d04ca4eac29e09b8e4e9d818c133'  # Pokemon - Crystal Version (UE) (V1.0) [C][!].gbc
CACHE = os.path.join(ROOT, 'tools', 'release', 'out')


def sha1(b): return hashlib.sha1(b).hexdigest()


def build(src):
    if subprocess.run(['make', 'crystal', '-j8'], cwd=src, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT).returncode:
        sys.exit(f'make failed in {src}')
    return open(os.path.join(src, 'pokecrystal.gbc'), 'rb').read()


def base_rom():
    src = os.path.join(CACHE, 'base-' + UPSTREAM_BASE)
    rom = os.path.join(src, 'pokecrystal.gbc')
    if not os.path.exists(rom):
        os.makedirs(src, exist_ok=True)
        subprocess.run(f'git archive {UPSTREAM_BASE} | tar -x -C "{src}"', shell=True, cwd=ROOT, check=True)
        build(src)
    data = open(rom, 'rb').read()
    if sha1(data) != BASE_SHA1:
        sys.exit(f'base ROM SHA-1 {sha1(data)} is not the official {BASE_SHA1}')
    return data


def make_ips(old, new):
    """IPS patch from old to new (same size, at most 16 MiB)."""
    assert len(old) == len(new) <= 0x1000000
    out = bytearray(b'PATCH'); i = 0
    while i < len(new):
        if old[i] == new[i]:
            i += 1; continue
        start = i
        if start == 0x454F46:  # this offset would read as the "EOF" marker
            start -= 1
        end = i
        # extend the record over short runs of equal bytes (cheaper than a new record)
        while end < len(new) and end - start < 0xFFFF:
            if old[end] != new[end]:
                end += 1; continue
            run = 0
            while end + run < len(new) and old[end + run] == new[end + run] and run < 6: run += 1
            if end + run < len(new) and run < 6 and end + run - start < 0xFFFF and old[end + run] != new[end + run]:
                end += run
            else:
                break
        out += start.to_bytes(3, 'big') + (end - start).to_bytes(2, 'big') + new[start:end]
        i = end
    return bytes(out + b'EOF')


def apply_ips(rom, patch):
    rom = bytearray(rom); assert patch[:5] == b'PATCH'; p = 5
    while patch[p:p + 3] != b'EOF':
        off = int.from_bytes(patch[p:p + 3], 'big'); n = int.from_bytes(patch[p + 3:p + 5], 'big'); p += 5
        if n == 0:
            rl = int.from_bytes(patch[p:p + 2], 'big'); rom[off:off + rl] = patch[p + 2:p + 3] * rl; p += 3
        else:
            rom[off:off + n] = patch[p:p + n]; p += n
    return bytes(rom)


def main():
    version = open(os.path.join(ROOT, 'VERSION')).read().strip()
    print('building base ROM ...', flush=True); old = base_rom()
    print('building this fork ...', flush=True); new = build(ROOT)
    patch = make_ips(old, new)
    if apply_ips(old, patch) != new:
        sys.exit('the patch does not reproduce the ROM')
    rel = os.path.join(ROOT, 'release'); os.makedirs(rel, exist_ok=True)
    name = f'pokecrystal-complete-dex-v{version}'
    open(os.path.join(rel, name + '.ips'), 'wb').write(patch)
    open(os.path.join(rel, name + '.gbc'), 'wb').write(new)
    sums = (f'{BASE_SHA1}  Pokemon - Crystal Version (UE) (V1.0) [C][!].gbc (base ROM)\n'
            f'{sha1(patch)}  {name}.ips\n{sha1(new)}  {name}.gbc (patched ROM)\n')
    open(os.path.join(rel, f'SHA1SUMS-v{version}.txt'), 'w').write(sums)
    print(sums + f'patch: {len(patch):,} bytes; files in release/')


if __name__ == '__main__':
    main()
