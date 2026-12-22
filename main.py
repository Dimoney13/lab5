from lab_python_patterns import (
    AnalyticDerivative,
    CachedFunction,
    FunctionFactory,
    NumericalDerivative,
)


def main():
    print('Лабораторная № 5. Вариант 24: арксинус и арккосинус')
    choice = input('Выберите функцию: 1 — арксинус, 2 — арккосинус [1]: ').strip() or '1'
    if choice not in ('1', '2'):
        print('Ошибка: выберите 1 или 2')
        return
    try:
        coefficient = float(input('Коэффициент [1]: ').strip().replace(',', '.') or '1')
        x = float(input('Значение x от -1 до 1 [0.5]: ').strip().replace(',', '.') or '0.5')
        function = FunctionFactory.create('arcsin' if choice == '1' else 'arccos', coefficient)
        cached = CachedFunction(function)
        print(f'\nФабрика создала: f(x) = {function.formula()}')
        print(f'Декоратор: f({x}) = {cached.value(x):.6f}')
        print(f'Повторный вызов: f({x}) = {cached.value(x):.6f}; вычислений: {cached.calculations}')
        print(f'Производная: f\'(x) = {function.derivative().formula()}')
        for name, strategy in [('Аналитически', AnalyticDerivative()), ('Численно', NumericalDerivative())]:
            try:
                print(f'{name}: f\'({x}) = {strategy.calculate(function, x):.6f}')
            except ValueError as error:
                print(f'{name}: {error}')
    except ValueError as error:
        print(f'Ошибка: {error}')


if __name__ == '__main__':
    main()
