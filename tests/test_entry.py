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


def test_write_entry_roundtrip(tmp_path=None):
    import tempfile, os
    from main import write_entry
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "sub", "entry.txt")
        assert write_entry(p) == ENTRY
        assert open(p, encoding="utf-8").read() == ENTRY


if __name__ == "__main__":
    test_length_within_gate()
    test_single_exact_price()
    test_one_line()
    test_write_entry_roundtrip()
    print("4 tests OK, entry length:", len(ENTRY))
