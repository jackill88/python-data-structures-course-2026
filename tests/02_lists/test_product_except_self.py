import importlib.util
import sys
from pathlib import Path

CHALLENGE_PATH = (
    Path(__file__).resolve().parents[2]
    / "02_lists"
    / "challenges"
    / "product_except_self.py"
)
spec = importlib.util.spec_from_file_location("product_except_self", CHALLENGE_PATH)
mod = importlib.util.module_from_spec(spec)
sys.modules["product_except_self"] = mod
spec.loader.exec_module(mod)

product_except_self = mod.product_except_self

def test_product():
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([2, 3]) == [3, 2]
