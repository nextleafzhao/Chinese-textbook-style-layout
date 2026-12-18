#!/usr/bin/env python3
"""Import verified local assets from the learning project (no network access)."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='learning repository root (contains src/ and baseline/)')
    parser.add_argument('--check', action='store_true', help='verify destination only, without writing')
    args = parser.parse_args()
    entries = json.loads((ROOT / 'tools/lower-assets.json').read_text(encoding='utf-8'))
    failures = []
    for item in entries:
        src, dst = args.source / item['source'], ROOT / item['target']
        candidate = dst if args.check else src
        if not candidate.is_file() or digest(candidate) != item['sha256']:
            failures.append(str(candidate))
        if not args.check and dst.exists() and (not dst.is_file() or digest(dst) != item['sha256']):
            failures.append(f'conflicting destination: {dst}')
    if failures:
        parser.exit(1, 'Missing or changed assets:\n' + '\n'.join(failures) + '\n')
    if not args.check:
        for item in entries:
            dst = ROOT / item['target']
            if not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(args.source / item['source'], dst)
    print(f'OK: {len(entries)} verified assets')

if __name__ == '__main__':
    main()
