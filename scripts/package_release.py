#!/usr/bin/env python3
"""Builds the release archives from a clean tree.

    python3 scripts/package_release.py [--out build/release] [PACKAGE...]

Each package is built from scratch in build/release-<package> (so CMake reads
the tag anew) and packed with LICENSE, the third-party notices and a README into
build/release/OpenCoD2-Plus-<version>-<package>.zip or .tar.gz, plus
SHA256SUMS. <version> is `git describe --tags --always`: v0.1.0 on the tag.
Refuses a tree with uncommitted changes. Needs what build_check.py's mingw,
mingw-client and linux variants need (the static SDL2 for the client).
"""
import argparse, hashlib, io, os, re, shutil, subprocess, sys, tarfile, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_check

ROOT = build_check.ROOT
REPO = 'https://github.com/OpenGamePlus/OpenCoD2-Plus'
SERVER_REPO = 'https://github.com/JotaJazz/OpenCoD2-Plus-Server'

# the servers are stock 1.3, which any 1.3 player can join; Plus servers are OpenCoD2-Plus Server's
PACKAGES = {
    'windows-client': (build_check.VARIANTS['mingw-client'], 'cod2_win32', 'cod2_win32.exe'),
    'windows-server': (build_check.VARIANTS['mingw'] + ['-DCOD2_PLUS_PROTOCOL=OFF'], 'cod2_win32_ded',
                       'cod2_win32_ded.exe'),
    'linux-server': (['-DCOD2_LINUX_DXVK=OFF', '-DCOD2_PLUS_PROTOCOL=OFF'], 'cod2_lnxded', 'cod2_lnxded'),
}

COMMON = """
Source code of this build: {repo}/tree/{commit}
License: GNU Affero General Public License v3.0 (LICENSE). Third-party
notices: THIRD_PARTY.txt.

Bugs: {repo}/issues. Say which archive you ran and paste the line that the
console command `version` prints; attach any cod2_crash_*.txt.

No game content is included: you need the data files of a copy of Call of
Duty 2 that you legally own. Not affiliated with, authorized or endorsed by
Activision Publishing, Inc. or Infinity Ward. "Call of Duty" is a trademark of
Activision Publishing, Inc., named here for identification only. Provided
as-is, without warranty of any kind. Still in development: expect bugs.
"""

README = {
    'windows-client': """OpenCoD2-Plus {version}: Windows client (32-bit)

Run cod2_win32.exe from your Call of Duty 2 folder (the one with main/), or
from anywhere with:

    cod2_win32.exe +set fs_basepath "C:\\path\\to\\CoD2" +connect IP:port

It needs your game's CD key, as the original does, and Direct3D 9's d3dx9
(installed with the game, or by Microsoft's DirectX End-User Runtime).
It plays on stock 1.3 servers and on CoD2 1.3 Plus servers, and hosts games
from its menu. Options > Graphics > Rendering Method Preference picks the
Direct3D 9 path; `d3d12` is full screen only.

The executable is not signed: Windows SmartScreen or an antivirus may warn.
SHA256SUMS on the release page lists its checksum.
""",
    'windows-server': """OpenCoD2-Plus {version}: Windows dedicated server (32-bit, stock 1.3)

    cod2_win32_ded.exe +set fs_basepath "C:\\path\\to\\CoD2" +set dedicated 2 +exec server.cfg +map mp_toujane

`dedicated 1` keeps it on the local network, `dedicated 2` lists it on the
master server. It speaks stock 1.3 (protocol 118): any 1.3 player can join,
CoD2x's included. It runs OpenCoD2-Plus Server ({server_repo}) with
libcod. It prints to its own window.
""",
    'linux-server': """OpenCoD2-Plus {version}: Linux dedicated server (32-bit, stock 1.3)

    ./cod2_lnxded +set fs_basepath /path/to/CoD2 +set dedicated 2 +exec server.cfg +map mp_toujane

It needs the 32-bit libc, libm, libz and libstdc++ (glibc 2.34 or newer). On
Debian or Ubuntu:

    sudo dpkg --add-architecture i386 && sudo apt update
    sudo apt install libc6:i386 zlib1g:i386 libstdc++6:i386

`dedicated 1` keeps it on the local network, `dedicated 2` lists it on the
master server. It speaks stock 1.3 (protocol 118): any 1.3 player can join,
CoD2x's included. It runs OpenCoD2-Plus Server ({server_repo}) with
libcod; for a CoD2 1.3 Plus server build that project with `make PLUS=1`.
""",
}

SDL2_NOTICE = """SDL2 (Windows client, linked statically): zlib license.
Simple DirectMedia Layer, Copyright (C) 1997-2024 Sam Lantinga <slouken@libsdl.org>.
https://www.libsdl.org/license.php
"""


def git(*args):
    return subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, text=True, check=True).stdout.strip()


def mit_notices(root):
    """The leading MIT notice of each file under src/libcod that carries one, each text once."""
    found = []
    for dirpath, _, files in sorted(os.walk(os.path.join(root, 'src', 'libcod'))):
        for name in sorted(files):
            text = open(os.path.join(dirpath, name), encoding='utf-8', errors='replace').read(8192)
            end = text.find('OTHER DEALINGS IN THE')
            if 'Permission is hereby granted' not in text[:end] or end < 0:
                continue
            block = text[:text.index('\n', end + 25) if '\n' in text[end + 25:] else len(text)]
            lines = [re.sub(r'^\s*(/\*=*|\*/?|\*=*/)?\s?', '', line).rstrip() for line in block.splitlines()]
            notice = '\n'.join(lines).strip('\n')
            if notice not in found:
                found.append(notice)
    return found


def third_party(root):
    mbedtls = open(os.path.join(root, 'src', 'libcod', 'mbedtls', 'LICENSE'), encoding='utf-8').read()
    speex = open(os.path.join(root, 'src', 'libcod', 'speex', 'COPYING'), encoding='utf-8').read()
    parts = ['Third-party code in these executables, with its licenses.\n',
             'SQLite: public domain. zlib: zlib license.\n',
             'This software is based in part on the work of the Independent JPEG Group (libjpeg 6).\n',
             SDL2_NOTICE, 'yyjson and parts of libcod: MIT license.\n'] + mit_notices(root) + \
            ['Speex (src/PC/speex, voice chat): BSD license.\n', speex,
             'Mbed TLS: Apache License 2.0.\n', mbedtls]
    return '\n\n'.join(p.rstrip('\n') for p in parts) + '\n'


def readme(package, version, commit):
    return (README[package] + COMMON).format(version=version, commit=commit, repo=REPO, server_repo=SERVER_REPO)


def build(package):
    flags, target, _ = PACKAGES[package]
    build_dir = os.path.join(ROOT, 'build', 'release-' + package)
    shutil.rmtree(build_dir, ignore_errors=True)  # a fresh configure reads the tag again
    subprocess.run(['cmake', '-S', ROOT, '-B', build_dir] + flags, cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['cmake', '--build', build_dir, '-j', str(os.cpu_count() or 4), '--target', target], cwd=ROOT,
                   check=True, stdout=subprocess.DEVNULL)
    problems = build_check.glibc_too_new(build_dir) + build_check.client_libraries(build_dir)
    if problems:
        sys.exit('\n'.join(problems))
    return build_dir


def pack(package, build_dir, version, commit, out):
    binary = PACKAGES[package][2]
    name = f'OpenCoD2-Plus-{version}-{package}'
    files = {binary: open(os.path.join(build_dir, binary), 'rb').read(),
             'LICENSE': open(os.path.join(ROOT, 'LICENSE'), 'rb').read(),
             'THIRD_PARTY.txt': third_party(ROOT).encode(),
             'README.txt': readme(package, version, commit).encode()}
    windows = package.startswith('windows')
    path = os.path.join(out, name + ('.zip' if windows else '.tar.gz'))
    if windows:
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
            for f, data in files.items():
                z.writestr(f'{name}/{f}', data.replace(b'\n', b'\r\n') if f.endswith(('.txt', 'LICENSE')) else data)
    else:
        with tarfile.open(path, 'w:gz') as t:
            for f, data in files.items():
                info = tarfile.TarInfo(f'{name}/{f}')
                info.size, info.mode = len(data), 0o755 if f == binary else 0o644
                info.mtime = int(git('show', '-s', '--format=%ct'))
                t.addfile(info, io.BytesIO(data))
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('packages', nargs='*', choices=list(PACKAGES))  # none: all
    ap.add_argument('--out', default=os.path.join(ROOT, 'build', 'release'))
    args = ap.parse_args()
    if git('status', '--porcelain', '--untracked-files=no'):
        sys.exit('uncommitted changes: a release is built from a commit')
    version, commit = git('describe', '--tags', '--always'), git('rev-parse', 'HEAD')
    if not re.fullmatch(r'v\d+\.\d+\.\d+', version):
        print(f'warning: {version} is not a release tag', file=sys.stderr)
    os.makedirs(args.out, exist_ok=True)
    paths = [pack(p, build(p), version, commit, args.out) for p in args.packages or list(PACKAGES)]
    with open(os.path.join(args.out, 'SHA256SUMS'), 'w') as sums:
        for path in paths:
            sums.write(f'{hashlib.sha256(open(path, "rb").read()).hexdigest()}  {os.path.basename(path)}\n')
    print('\n'.join(paths))


if __name__ == '__main__':
    main()
