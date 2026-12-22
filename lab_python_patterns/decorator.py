from .functions import Function


class CachedFunction(Function):
    def __init__(self, function):
        self.function = function
        self._cache = {}
        self.calculations = 0

    def _check_x(self, x, *, strict=False):
        self.function._check_x(x, strict=strict)

    def value(self, x):
        self._check_x(x)
        if x not in self._cache:
            result = self.function.value(x)
            self._cache[x] = result
            self.calculations += 1
        return self._cache[x]

    def derivative(self):
        return CachedFunction(self.function.derivative())

    def formula(self):
        return self.function.formula()
