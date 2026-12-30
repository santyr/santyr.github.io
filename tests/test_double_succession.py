"""Offline expectations for Lightning Goats 01B. No network or signing.

Direct invocation emits the synthetic schedule. Pass a JSON capture to compare
normalized observations. The caller must independently verify the evidence.
"""
from itertools import permutations
import json
import sys
import unittest


# Each label denotes a distinct authorized operation for the same predecessor.
# A sorts before B by canonical CID. None means no expected-chain receipt.
CASES = {
    "single": ({"A": (100, 2, 0)}, True),
    "earlier-block": ({"A": (101, 0, 0), "B": (100, 2, 0)}, True),
    "same-block": ({"A": (100, 2, 0), "B": (100, 1, 3)}, True),
    "same-batch": ({"A": (100, 2, 0), "B": (100, 2, 1)}, True),
    "equal-position-fixture": ({"A": (100, 2, 0), "B": (100, 2, 0)}, True),
    "one-provisional": ({"A": None, "B": (100, 2, 0)}, True),
    "both-provisional": ({"A": None, "B": None}, True),
    "missing-earlier-batch": ({"A": (101, 0, 0)}, False),
    "batch-recovered": ({"A": (101, 0, 0), "B": (100, 2, 0)}, True),
    "after-reorg": ({"A": (101, 0, 0), "B": None}, True),
}


def expected(receipts, complete):
    ranked = [(ordinal, label) for label, ordinal in receipts.items()
              if ordinal is not None]
    # An incomplete view can have a local head. Never authorize from it.
    head = min(ranked)[1] if ranked else "parent"
    return head, int(complete and bool(ranked))


def schedule():
    for name, (receipts, complete) in CASES.items():
        for order in permutations(receipts):
            yield {"case": name, "order": "".join(order),
                   "receipts": receipts, "complete": complete}


def compare(rows):
    """Compare a full fixture matrix, including restart and redemption."""
    pending = {(s["case"], s["order"], port)
               for s in schedule() for port in ("rust", "typescript")}
    for row in rows:
        key = (row["case"], row["order"], row["port"])
        if key not in pending:
            raise ValueError(f"duplicate or unexpected observation: {key}")
        pending.remove(key)
        head, count = expected(*CASES[row["case"]])
        actual = (row["confirmed"], row["replayed"], row["deliveries"],
                  row["beneficiary"], row["stale_extension"])
        target = (head, head, count, head if count else None, False)
        if actual != target or type(actual[2]) is not int or actual[4] is not False:
            raise ValueError(f"{key}: expected {target}, received {actual}")
    if pending:
        raise ValueError(f"missing {len(pending)} observations")


class SuccessionTests(unittest.TestCase):
    def test_policy(self):
        heads = ["A", "B", "B", "A", "A", "B", "parent", "A", "B", "A"]
        counts = [1, 1, 1, 1, 1, 1, 0, 0, 1, 1]
        for case, target in zip(CASES.values(), zip(heads, counts), strict=True):
            self.assertEqual(expected(*case), target)

    def test_comparison(self):
        rows = []
        for item in schedule():
            h, n = expected(item["receipts"], item["complete"])
            for port in ("rust", "typescript"):
                rows.append(dict(case=item["case"], order=item["order"], port=port,
                                 confirmed=h, replayed=h, deliveries=n,
                                 beneficiary=h if n else None, stale_extension=False))
        compare(rows)
        for invalid in (rows[:-1], rows + rows[:1]):
            with self.assertRaises(ValueError):
                compare(invalid)
        for field, bad in (("confirmed", "B"), ("replayed", "B"),
                           ("deliveries", 2), ("beneficiary", "B"),
                           ("stale_extension", True)):
            with self.assertRaises(ValueError):
                compare([dict(rows[0], **{field: bad})] + rows[1:])


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print(json.dumps(list(schedule()), indent=2))
    else:
        with open(sys.argv[1], encoding="utf-8") as source:
            compare(json.load(source))
        print("Fixture observations match. Evidence provenance requires separate review.")
