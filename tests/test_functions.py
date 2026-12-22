import math
import unittest

from lab_python_patterns import (
    AnalyticDerivative,
    ArcCos,
    ArcSin,
    CachedFunction,
    FunctionFactory,
    NumericalDerivative,
)


class FunctionTests(unittest.TestCase):
    def test_factory_creates_requested_function(self):
        self.assertIsInstance(FunctionFactory.create('arcsin'), ArcSin)
        self.assertIsInstance(FunctionFactory.create('arccos'), ArcCos)
        with self.assertRaises(ValueError):
            FunctionFactory.create('unknown')

    def test_functions_and_derivatives(self):
        sine = FunctionFactory.create('arcsin', 2)
        cosine = FunctionFactory.create('arccos', 2)
        self.assertAlmostEqual(sine.value(0.5), math.pi / 3)
        self.assertAlmostEqual(cosine.value(0.5), 2 * math.pi / 3)
        self.assertAlmostEqual(sine.derivative().value(0.5), 2 / math.sqrt(0.75))
        self.assertAlmostEqual(cosine.derivative().value(0.5), -2 / math.sqrt(0.75))
        self.assertAlmostEqual(sine.derivative().derivative().value(0.5), 1 / 0.75 ** 1.5)

    def test_domain_boundaries(self):
        function = FunctionFactory.create('arcsin')
        self.assertAlmostEqual(function.value(1), math.pi / 2)
        for x in (-1, 1):
            with self.assertRaises(ValueError):
                function.derivative().value(x)
        for x in (-1.1, 1.1, float('nan'), True):
            with self.assertRaises(ValueError):
                function.value(x)

    def test_cache_and_transparent_derivative(self):
        function = CachedFunction(FunctionFactory.create('arccos'))
        self.assertEqual(function.value(0.5), function.value(0.5))
        self.assertEqual(function.calculations, 1)
        self.assertAlmostEqual(function.derivative().value(0), -1)
        with self.assertRaises(ValueError):
            function.value(True)

    def test_strategies_produce_equivalent_derivatives(self):
        for kind in ('arcsin', 'arccos'):
            function = FunctionFactory.create(kind, 2)
            analytic = AnalyticDerivative().calculate(function, 0.5)
            numerical = NumericalDerivative().calculate(function, 0.5)
            self.assertAlmostEqual(analytic, numerical, places=7)
        with self.assertRaises(ValueError):
            NumericalDerivative().calculate(FunctionFactory.create('arcsin'), 1)
        with self.assertRaises(ValueError):
            NumericalDerivative(0)


if __name__ == '__main__':
    unittest.main()
