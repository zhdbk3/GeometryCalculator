import sys
import types
import unittest
from pathlib import Path

# Stub pywebview so backend/src/problem.py can be imported in headless test environments
if "webview" not in sys.modules:
    webview_stub = types.ModuleType("webview")
    webview_stub.FileDialog = type("FileDialog", (), {"SAVE": 1, "OPEN": 2})
    webview_stub.windows = []
    sys.modules["webview"] = webview_stub

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from problem import Problem

REAL_DOMAIN = {"negative": True, "zero": True, "positive": True}
POSITIVE_DOMAIN = {"negative": False, "zero": False, "positive": True}


class TestProblemSolve(unittest.TestCase):
    def test_integer_powers_of_real_and_positive_symbol(self):
        for domain in (REAL_DOMAIN, POSITIVE_DOMAIN):
            p = Problem()
            p.add_symbol("a", domain)

            self.assertEqual(p.solve("a**0"), ["a^{0} = 1"])
            self.assertEqual(p.solve("a**1"), ["a^{1} = a"])
            self.assertEqual(p.solve("a**2"), ["a^{2} = a^{2}"])
            self.assertEqual(p.solve("a**3"), ["a^{3} = a^{3}"])
            self.assertEqual(p.solve("a**-2"), ["\\frac{1}{a^{2}} = \\frac{1}{a^{2}}"])

    def test_sqrt_even_powers_of_real_and_positive_symbol(self):
        p_real = Problem()
        p_real.add_symbol("a", REAL_DOMAIN)
        self.assertEqual(p_real.solve("sqrt(a**2)"), ["\\sqrt{a^{2}} = \\left|{a}\\right|"])
        self.assertEqual(p_real.solve("sqrt(a**4)"), ["\\sqrt{a^{4}} = a^{2}"])
        self.assertEqual(p_real.solve("sqrt(a**6)"), ["\\sqrt{a^{6}} = a^{2} \\left|{a}\\right|"])

        p_pos = Problem()
        p_pos.add_symbol("a", POSITIVE_DOMAIN)
        self.assertEqual(p_pos.solve("sqrt(a**2)"), ["\\sqrt{a^{2}} = a"])
        self.assertEqual(p_pos.solve("sqrt(a**4)"), ["\\sqrt{a^{4}} = a^{2}"])
        self.assertEqual(p_pos.solve("sqrt(a**6)"), ["\\sqrt{a^{6}} = a^{3}"])

    def test_solve_with_conditions(self):
        p = Problem()
        p.add_symbol("a", REAL_DOMAIN)
        p.add_symbol("b", REAL_DOMAIN)
        p.add_expr_eq("a + b", "3")
        self.assertEqual(p.solve("2*a + 2*b"), ["2 a + 2 b = 6"])

        p2 = Problem()
        p2.add_symbol("a", REAL_DOMAIN)
        p2.add_expr_eq("a**2", "4")
        self.assertEqual(set(p2.solve("a**3")), {"a^{3} = -8", "a^{3} = 8"})

        p3 = Problem()
        p3.add_symbol("a", REAL_DOMAIN)
        p3.add_expr_eq("a", "1")
        p3.add_expr_eq("a", "2")
        self.assertEqual(p3.solve("a**2"), [])


if __name__ == "__main__":
    unittest.main()
