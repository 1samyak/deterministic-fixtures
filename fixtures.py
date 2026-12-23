"""Generate deterministic synthetic test records; no real customer data."""
import argparse
import hashlib
import json

CATEGORIES = ("alpha", "beta", "gamma")
STATUSES = ("pending", "complete", "cancelled")


def generate(seed, count):
    """Yield reproducible identifiers, categories, statuses and integer quantities."""
    if not isinstance(seed, str) or len(seed) > 1024:
        raise ValueError("seed must be a string of up to 1024 characters")
    if isinstance(count, bool) or not isinstance(count, int) or not 0 <= count <= 100000:
        raise ValueError("count must be an integer from 0 to 100000")
    for index in range(count):
        token = json.dumps([seed, index], ensure_ascii=True, separators=(",", ":")).encode()
        digest = hashlib.sha256(token).digest()
        yield {"id": f"fixture-{index:06d}-{digest.hex()[:12]}",
               "category": CATEGORIES[digest[0] % len(CATEGORIES)],
               "status": STATUSES[digest[1] % len(STATUSES)],
               "quantity": 1 + int.from_bytes(digest[2:4], "big") % 100}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", default="example")
    parser.add_argument("--count", default=5, type=int)
    args = parser.parse_args()
    try:
        for record in generate(args.seed, args.count):
            print(json.dumps(record, sort_keys=True))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
