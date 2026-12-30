"""Basic descriptive statistics for numeric iterables."""

import math
from collections import Counter


class StatisticsError(ValueError):
    pass


def mean(data):
    data = list(data)
    if not data:
        raise StatisticsError('mean requires at least one data point')
    return sum(data) / len(data)


def median(data):
    data = sorted(data)
    n = len(data)
    if not n:
        raise StatisticsError('no median for empty data')
    middle = n // 2
    if n % 2:
        return data[middle]
    return (data[middle - 1] + data[middle]) / 2


def median_low(data):
    data = sorted(data)
    if not data:
        raise StatisticsError('no median for empty data')
    return data[(len(data) - 1) // 2]


def median_high(data):
    data = sorted(data)
    if not data:
        raise StatisticsError('no median for empty data')
    return data[len(data) // 2]


def mode(data):
    counts = Counter(data).most_common(1)
    if not counts:
        raise StatisticsError('no mode for empty data')
    return counts[0][0]


def multimode(data):
    counts = Counter(data).most_common()
    if not counts:
        return []
    highest = counts[0][1]
    return [value for value, count in counts if count == highest]


def _variance(data, center, sample):
    data = list(data)
    n = len(data)
    if n < (2 if sample else 1):
        raise StatisticsError('variance requires more data points')
    if center is None:
        center = mean(data)
    return sum((x - center) ** 2 for x in data) / (n - 1 if sample else n)


def variance(data, xbar=None):
    return _variance(data, xbar, True)


def pvariance(data, mu=None):
    return _variance(data, mu, False)


def stdev(data, xbar=None):
    return math.sqrt(variance(data, xbar))


def pstdev(data, mu=None):
    return math.sqrt(pvariance(data, mu))