import unittest


class BoolOpSuspensionTest(unittest.TestCase):
    def test_requested_case_after_explicit_suspension_resume(self):
        def check(enabled, focus):
            selected = enabled and focus
            if selected:
                return 1
            return 0

        for i in range(1000):
            self.assertEqual(check(False, False), 0)
            self.assertEqual(check(True, False), 0)
            self.assertEqual(check(True, True), 1)

    def test_requested_minimal_case(self):
        def check(enabled, focus):
            selected = enabled and focus
            if selected:
                return 1
            return 0

        self.assertEqual(check(True, True), 1)
        self.assertEqual(check(True, False), 0)
        self.assertEqual(check(False, True), 0)

    def test_operand_values_and_nested_expressions(self):
        self.assertIs(True and 7, 7)
        self.assertIs(False and 7, False)
        self.assertIs(True or 7, True)
        self.assertIs(False or 7, 7)
        self.assertIs((True and 8) or 9, 8)
        self.assertIs((False or 8) and 9, 9)

    def test_short_circuit_side_effects(self):
        effects = []

        def mark(value):
            effects.append(value)
            return value

        self.assertIs(False and mark(True), False)
        self.assertEqual(effects, [])
        self.assertIs(True or mark(False), True)
        self.assertEqual(effects, [])
        self.assertIs(True and mark(3), 3)
        self.assertEqual(effects, [3])
        self.assertIs(False or mark(4), 4)
        self.assertEqual(effects, [3, 4])

    def test_requested_case_inside_function(self):
        def check(enabled, focus):
            selected = enabled and focus
            if selected:
                return 1
            return 0

        self.assertEqual(check(True, True), 1)


if __name__ == "__main__":
    unittest.main()