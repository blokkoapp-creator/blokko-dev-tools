#!/usr/bin/env python3
"""Validate a simple grid-based block model (Python 3.9+, no dependencies)."""
import argparse
import json
from collections import deque
from pathlib import Path


def validate(model):
    if not isinstance(model, dict) or not isinstance(model.get('blocks'), list):
        return ['Expected an object containing a blocks array.']
    errors, occupied = [], set()
    for i, block in enumerate(model['blocks']):
        if not isinstance(block, dict) or any(type(block.get(k)) is not int for k in ('x', 'y', 'z')):
            errors.append(f'Block {i}: x, y, z must be integers.')
            continue
        p = tuple(block[k] for k in ('x', 'y', 'z'))
        if p[1] < 0:
            errors.append(f'Block {i}: below ground at {p}.')
        if p in occupied:
            errors.append(f'Block {i}: duplicate position {p}.')
        occupied.add(p)
    if errors:
        return errors
    ground = {p for p in occupied if p[1] == 0}
    visited = set(ground)
    queue = deque(ground)
    while queue:
        x, y, z = queue.popleft()
        for p in ((x+1,y,z),(x-1,y,z),(x,y+1,z),(x,y-1,z),(x,y,z+1),(x,y,z-1)):
            if p in occupied and p not in visited:
                visited.add(p)
                queue.append(p)
    for p in sorted(occupied - visited):
        errors.append(f'Block at {p}: no face-connected path to ground.')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path)
    args = parser.parse_args()
    try:
        model = json.loads(args.model.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        print(f'Cannot read model: {exc}')
        return 2
    errors = validate(model)
    if errors:
        print('\n'.join(errors))
        return 1
    print('Model passed validation.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
