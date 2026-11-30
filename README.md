# BLOKKO Dev Tools

A small independent open-source utility for validating grid-based 3D block models, inspired by the needs of block-building games. It does not contain the BLOKKO game's proprietary source code or assets.

## Features

- Detects overlapping blocks and invalid integer coordinates.
- Rejects blocks below the ground plane (`y = 0`).
- Finds floating blocks without a face-connected path to the ground using breadth-first search.
- Runs locally with Python 3.9+ and no third-party dependencies.

## Usage

```sh
python3 validate.py examples/bridge.json
python3 -m unittest discover -s tests -v
```

Input format:

```json
{"blocks": [{"x": 0, "y": 0, "z": 0}, {"x": 0, "y": 1, "z": 0}]}
```

Exit codes: `0` valid, `1` validation failure, `2` unreadable or invalid JSON.

This initial release supports unit cubes on an integer grid only. It does not simulate structural physics, slopes, or game-specific attachment rules. The schema is standalone and may require an adapter for existing game formats. There are no established adoption or download figures yet.

## Contributing

Bug reports, tests, and format adapters are welcome. Please avoid submitting proprietary game assets or source code.

## License

MIT.
