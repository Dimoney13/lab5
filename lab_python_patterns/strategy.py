from abc import ABC, abstractmethod
from math import isfinite


class DerivativeStrategy(ABC):
    @abstractmethod
    def calculate(self, function, x):
        raise NotImplementedError


class AnalyticDerivative(DerivativeStrategy):
    def calculate(self, function, x):
        return function.derivative().value(x)


class NumericalDerivative(DerivativeStrategy):
    def __init__(self, step=1e-5):
        if isinstance(step, bool) or not isinstance(step, (int, float)) or not isfinite(step) or step <= 0:
            raise ValueError('Шаг должен быть положительным конечным числом')
        self.step = step

    def calculate(self, function, x):
        function._check_x(x, strict=True)
        return (function.value(x + self.step) - function.value(x - self.step)) / (2 * self.step)
