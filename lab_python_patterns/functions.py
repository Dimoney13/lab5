from abc import ABC, abstractmethod
from math import acos, asin, isfinite, sqrt


class Function(ABC):
    def __init__(self, coefficient=1.0):
        if isinstance(coefficient, bool) or not isinstance(coefficient, (int, float)) or not isfinite(coefficient):
            raise ValueError('Коэффициент должен быть конечным числом')
        self.coefficient = float(coefficient)

    def _check_x(self, x, *, strict=False):
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not isfinite(x):
            raise ValueError('x должен быть конечным числом')
        if not (-1 < x < 1 if strict else -1 <= x <= 1):
            raise ValueError('x находится вне области определения функции')

    @abstractmethod
    def value(self, x):
        raise NotImplementedError

    @abstractmethod
    def derivative(self):
        raise NotImplementedError

    @abstractmethod
    def formula(self):
        raise NotImplementedError

    def __str__(self):
        return self.formula()


class ArcSin(Function):
    def value(self, x):
        self._check_x(x)
        return self.coefficient * asin(x)

    def derivative(self):
        return ArcDerivative(self.coefficient)

    def formula(self):
        return f'{self.coefficient:g} * arcsin(x)'


class ArcCos(Function):
    def value(self, x):
        self._check_x(x)
        return self.coefficient * acos(x)

    def derivative(self):
        return ArcDerivative(-self.coefficient)

    def formula(self):
        return f'{self.coefficient:g} * arccos(x)'


class ArcDerivative(Function):
    def value(self, x):
        self._check_x(x, strict=True)
        return self.coefficient / sqrt(1 - x * x)

    def derivative(self):
        return ArcSecondDerivative(self.coefficient)

    def formula(self):
        return f'{self.coefficient:g} / sqrt(1 - x²)'


class ArcSecondDerivative(Function):
    def value(self, x):
        self._check_x(x, strict=True)
        return self.coefficient * x / (1 - x * x) ** 1.5

    def derivative(self):
        raise NotImplementedError('Третья производная не реализована')

    def formula(self):
        return f'{self.coefficient:g} * x / (1 - x²)^(3/2)'
