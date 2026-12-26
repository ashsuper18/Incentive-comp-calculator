import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from calculator import payout

def test_below_threshold():
    assert payout(100, 60, 1000)[1] == 0
def test_at_90():
    assert payout(100, 90, 1000) == (90.0, 900.0, [])
def test_accelerator():
    assert payout(100, 110, 1000)[1] == 1150.0
def test_cap():
    att, amt, flags = payout(100, 300, 1000)
    assert amt == 2000.0 and "capped" in flags
def test_zero_target():
    assert payout(0, 10, 1000)[2] == ["missing_or_zero_target"]
