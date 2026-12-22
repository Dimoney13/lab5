from behave import given, then, when

from lab_python_patterns import AnalyticDerivative, CachedFunction, FunctionFactory, NumericalDerivative


@given('создана функция "{kind}" с коэффициентом {coefficient:g}')
def create_function(context, kind, coefficient):
    context.function = FunctionFactory.create(kind, coefficient)


@when('значение функции вычисляется для x = {x:g}')
def calculate_value(context, x):
    context.x = x
    context.result = context.function.value(x)


@then('результат равен {expected:g}')
def check_result(context, expected):
    assert abs(context.result - expected) < 1e-10


@then('аналитическая производная в этой точке равна {expected:g}')
def check_derivative(context, expected):
    assert abs(AnalyticDerivative().calculate(context.function, context.x) - expected) < 1e-10


@when('функция с кэшем дважды вычисляется для x = {x:g}')
def calculate_twice(context, x):
    context.cached = CachedFunction(context.function)
    context.cached.value(x)
    context.cached.value(x)


@then('исходная функция вычислена {count:d} раз')
def check_calculations(context, count):
    assert context.cached.calculations == count


@when('значение функции вычисляется для недопустимого x = {x:g}')
def calculate_invalid(context, x):
    context.error = None
    try:
        context.function.value(x)
    except ValueError as error:
        context.error = error


@then('возникает ошибка области определения')
def check_error(context):
    assert isinstance(context.error, ValueError)


@when('производные вычисляются для x = {x:g}')
def calculate_derivatives(context, x):
    context.analytic = AnalyticDerivative().calculate(context.function, x)
    context.numerical = NumericalDerivative().calculate(context.function, x)


@then('разница между результатами меньше {tolerance:g}')
def check_difference(context, tolerance):
    assert abs(context.analytic - context.numerical) < tolerance
