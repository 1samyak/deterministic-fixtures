# Deterministic Fixtures

Generate repeatable synthetic JSON Lines data for examples, tests and local development. No dependencies or external data. SHA-256 of a seed and record index yields stable fixture attributes.

    python fixtures.py --seed demo --count 3
    python fixtures.py --seed demo --count 20 > synthetic.jsonl
    python -m unittest -v

Each row has a synthetic identifier, category, status and integer quantity. Same seed and index produce the same values; requesting more rows preserves earlier records. Output is streamed, and count is bounded at 100,000.

Synthetic fixtures are not statistically representative of real user behavior, are not cryptographically random secrets, and should not be presented as real data.

Python 3.10+. MIT licensed.
