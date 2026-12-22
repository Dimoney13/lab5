from .functions import ArcCos, ArcSin


class FunctionFactory:
    @staticmethod
    def create(kind, coefficient=1.0):
        if kind == 'arcsin':
            return ArcSin(coefficient)
        if kind == 'arccos':
            return ArcCos(coefficient)
        raise ValueError('Неизвестный тип функции: выберите arcsin или arccos')
