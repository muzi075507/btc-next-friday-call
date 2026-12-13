import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from main import ENTRY


def test_length_within_gate():
    assert 1 <= len(ENTRY) <= 160


def test_single_exact_price():
    prices = re.findall(r"\$[\d,]+", ENTRY)
    assert prices[0] == "$46,850"


def test_one_line():
    assert "\n" not in ENTRY.strip()


if __name__ == "__main__":
    test_length_within_gate()
    test_single_exact_price()
    test_one_line()
    print("3 tests OK, entry length:", len(ENTRY))
