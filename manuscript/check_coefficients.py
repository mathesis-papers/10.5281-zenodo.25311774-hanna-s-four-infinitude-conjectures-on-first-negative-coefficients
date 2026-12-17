from math import comb
from fractions import Fraction


def multiply(left, right, degree):
    result = [0] * (min(degree, len(left) + len(right) - 2) + 1)
    for index, left_value in enumerate(left):
        for offset in range(min(len(result) - index, len(right))):
            result[index + offset] += left_value * right[offset]
    return result


def power(series, exponent, degree):
    result = [1]
    while exponent:
        if exponent % 2:
            result = multiply(result, series, degree)
        exponent //= 2
        if exponent:
            series = multiply(series, series, degree)
    return result


def coefficient_from_reversion(parameter, degree):
    exponent = 2 * degree + 1
    numerator = sum(
        (-1) ** count * comb(exponent, count)
        * comb(exponent - count, degree - parameter * count)
        for count in range(degree // parameter + 1)
    )
    quotient, remainder = divmod(numerator, exponent)
    if remainder:
        raise ArithmeticError('The reversion coefficient is not integral')
    return quotient


def series_from_equation(parameter, degree_limit):
    terms = [1]
    for degree in range(1, degree_limit + 1):
        value = sum(terms[index] * terms[degree - 1 - index]
                    for index in range(degree))
        if degree >= parameter:
            value -= power(terms, 2 * parameter, degree - parameter)[degree - parameter]
        terms.append(value)
    return terms


def main():
    expected_indices = (3, 5, 8, 11, 14, 17, 21, 25, 30, 35, 40)
    expected_magnitudes = (1, 3, 382, 15596, 428751, 1390598, 1036726902,
                           59595779523, 374973153024631, 390927908309636208,
                           287315311734503241860)
    expected_predecessors = (1, 6, 65, 1302, 85425, 7316310, 978911960,
                             196901769732, 55193621225743, 11189954978322600,
                             10087627980546480826)
    expected_difference_rows = (3, 2, 3, 3, 3, 3, 4, 4, 5, 5, 5)
    degree_limit = 64
    indices, magnitudes, predecessors = [], [], []
    for parameter in range(2, 13):
        terms = series_from_equation(parameter, degree_limit)
        for degree, term in enumerate(terms):
            assert term == coefficient_from_reversion(parameter, degree), (parameter, degree)
        for degree in range(parameter + 1):
            catalan = comb(2 * degree, degree) // (degree + 1)
            assert terms[degree] == catalan - (degree == parameter), (parameter, degree)
        first_negative = next(index for index, term in enumerate(terms) if term < 0)
        indices.append(first_negative)
        magnitudes.append(-terms[first_negative])
        predecessors.append(terms[first_negative - 1])
    assert tuple(indices) == expected_indices
    assert tuple(magnitudes) == expected_magnitudes
    assert tuple(predecessors) == expected_predecessors
    differences = (indices[0], *(right - left for left, right in zip(indices, indices[1:])))
    assert differences == expected_difference_rows
    print('Equation recursion and reversion agree on 715 coefficients (2 <= n <= 12, 0 <= m <= 64).')
    print('Catalan coefficients agree below n and differ by 1 at n for the same parameters.')
    print('Rows 2 through 12 agree with A395835, A395836, A395837 and A395838.')
    print('A395838 begins with M(2) and then uses the backward differences at its table indices.')
    checked = 0
    for parameter in range(2, 31):
        for degree in range(parameter, 201):
            first_ratio = Fraction(degree)
            for factor in range(1, parameter):
                first_ratio *= Fraction(degree - factor, degree + factor + 1)
            if first_ratio < 1:
                assert coefficient_from_reversion(parameter, degree) > 0
                checked += 1
    print(f'The exact first-ratio positivity condition holds in {checked} cases '
          '(2 <= n <= 30, n <= m <= 200).')


if __name__ == '__main__':
    main()
