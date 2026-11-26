"""数值区间与奇偶判断样例模块：用于观察函数级指标的细微变化。"""


def clamp(value, upper):
    return max(0, min(value, upper))


def is_even(number):
    return number % 2 == 0
