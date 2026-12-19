"""Synthetic voucher ledger. Run with python3 examples/test_retry.py."""
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    reference: str
    debit_fils: int
    voucher_id: str


def audit(entries, reference, price_fils, opening_fils, closing_fils, stock_before, stock_after):
    """Check an isolated scenario with no unrelated wallet or inventory activity."""
    matches = [item for item in entries if item.reference == reference]
    errors = set()
    if len(matches) != 1:
        errors.add("posting count")
    if sum(item.debit_fils for item in matches) != price_fils:
        errors.add("posted amount")
    if len({item.voucher_id for item in matches if item.voucher_id}) != 1:
        errors.add("voucher count")
    if opening_fils - closing_fils != price_fils:
        errors.add("wallet")
    if stock_before - stock_after != 1:
        errors.add("stock")
    return errors


class RetryTests(unittest.TestCase):
    # A client retries after a timeout. Inspect the final ledger after both attempts.
    original = Entry("DEMO-07", 5000, "V01")

    def check_ledger(self, entries, balance=15000, stock=7):
        return audit(entries, "DEMO-07", 5000, 20000, balance, 8, stock)

    def test_one_purchase_after_retry(self):
        self.assertEqual(self.check_ledger([self.original]), set())

    def test_duplicate_purchase(self):
        duplicate = Entry("DEMO-07", 5000, "V02")
        self.assertEqual(self.check_ledger([self.original, duplicate], 10000, 6),
                         {"posting count", "posted amount", "voucher count", "wallet", "stock"})

    def test_wallet_debited_twice(self):
        self.assertEqual(self.check_ledger([self.original], 10000), {"wallet"})

    def test_stock_decremented_twice(self):
        self.assertEqual(self.check_ledger([self.original], stock=6), {"stock"})

    def test_missing_voucher(self):
        self.assertEqual(self.check_ledger([Entry("DEMO-07", 5000, "")]), {"voucher count"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
