# Deterministic Fixtures

Generate stable fake records for demos and tests without keeping a copy of production data. Each line depends on the seed and its index, so increasing the fixture size preserves all earlier records.

```sh
python fixtures.py --seed demo --count 3
```

```jsonl
{"category": "beta", "id": "fixture-000000-2bc9dde8f5f4", "quantity": 9, "status": "pending"}
{"category": "alpha", "id": "fixture-000001-488d73d07057", "quantity": 49, "status": "pending"}
{"category": "alpha", "id": "fixture-000002-d20dd27faad4", "quantity": 88, "status": "complete"}
```

Write a larger file for fixture-based integration tests:

```sh
python fixtures.py --seed demo --count 20 > synthetic.jsonl
```

A SHA-256 digest derives the ID fragment, category, status and integer quantity. The generator streams rows and allows up to 100,000 records. Identical seed/index pairs produce identical rows; `generate(seed, count)` can be imported by test code. Invalid counts or seed types raise ValueError (CLI input errors exit 2).

These records are synthetic, not a representative simulation of real customer behavior or cryptographically secure secrets. No user data or external dependencies are used.

Python 3.10+.

```sh
python -m unittest -v
```

MIT licensed.
