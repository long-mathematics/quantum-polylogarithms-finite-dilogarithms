#!/usr/bin/env python3
"""Check the delivered files before regenerating the mutable certificates."""
import hashlib
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    expected = json.loads((root/'SHA256SUMS.json').read_text())
    failures = []
    for name, digest in expected.items():
        path = root/name
        if not path.is_file():
            failures.append({'file': name, 'reason': 'missing'})
        elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            failures.append({'file': name, 'reason': 'changed'})
    print(json.dumps({'files_checked': len(expected), 'all_match': not failures,
                      'failures': failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == '__main__':
    main()
