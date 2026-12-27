"""Exact finite checks for the readout examples and the rectangle estimates."""

from fractions import Fraction
from itertools import product


def check_qubit_refinement():
    # The Bell coefficient vectors omit a common factor 1/sqrt(2).
    bell = [[1, 0, 0, sign] for sign in (1, -1)]
    minus = [[Fraction(x * y, 2) for y in bell[1]] for x in bell[1]]
    plus = [[int(i == j) - minus[i][j] for j in range(4)] for i in range(4)]
    for i, j in product(range(2), repeat=2):
        reduced_probe = Fraction(
            sum(bell[0][2 * i + k] * bell[0][2 * j + k] for k in range(2)), 2
        )
        assert reduced_probe == Fraction(int(i == j), 2)
        total = Fraction(sum((-1) ** ((i + j) * k) for k in range(2)), 2)
        assert total == int(i == j)
        for r, s in product(range(2), repeat=2):
            # Probe matrix unit |r><s| tested on a system basis input.
            probability = Fraction(int(r == s) * (-1) ** (i * (r + s)), 2)
            assert probability == Fraction(int(r == s), 2)
        recovered_total = 0
        for outcome, effect in enumerate((plus, minus)):
            entry = sum(
                bell[i][r] * effect[r][s] * bell[j][s]
                for r, s in product(range(4), repeat=2)
            ) / 2
            assert entry == int(i == j == outcome)
            recovered_total += entry
        assert recovered_total == total


def check_transfer_bounds():
    radius = Fraction(1, 16)
    max_spatial_distance = 2 * radius
    min_time = 1 - 2 * radius
    max_time = 1 + 2 * radius
    assert max_spatial_distance < min_time
    assert 6 - 2 * radius > max_time
    assert 1 - max_time**2 / 4 == Fraction(175, 256) > Fraction(1, 2)
    readout_radius = Fraction(1, 200)
    readout_time = Fraction(1, 4)
    spatial_offset = Fraction(3, 5)
    assert spatial_offset - radius - readout_radius > readout_time + radius + readout_radius
    assert 1 - readout_time - radius - readout_radius > spatial_offset + radius + readout_radius
    one_rectangle = Fraction(1, 10) * (2 * radius) ** 2
    a = one_rectangle / 2
    assert a == Fraction(1, 1280) < Fraction(1, 100)
    assert Fraction(1, 4) - a**2 / (2 * (1 - a**2)) > 0
    d = 2 * a
    assert d == Fraction(1, 640)
    assert d**2 / (1 - d**2) < 1


if __name__ == "__main__":
    check_qubit_refinement()
    check_transfer_bounds()
    print("Bell readout, both branches on all four matrix units, and active marginal passed.")
    print("Two-field geometry, Bessel bound, and both inverse estimates passed.")

