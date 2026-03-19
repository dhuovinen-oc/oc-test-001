import subprocess
import sys
import unittest

from factorial import factorial


class FactorialFunctionTests(unittest.TestCase):
    def test_factorial_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_factorial_five(self):
        self.assertEqual(factorial(5), 120)

    def test_factorial_negative_raises(self):
        with self.assertRaises(ValueError):
            factorial(-1)


class FactorialCliTests(unittest.TestCase):
    def test_cli_outputs_result(self):
        result = subprocess.run(
            [sys.executable, "factorial.py", "6"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "720")

    def test_cli_rejects_negative_input(self):
        result = subprocess.run(
            [sys.executable, "factorial.py", "-3"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("undefined for negative integers", result.stderr)


if __name__ == "__main__":
    unittest.main()
