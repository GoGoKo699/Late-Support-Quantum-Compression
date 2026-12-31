"""Integrate the complex 2-by-2 overlap law on two ordered triangles."""
from fractions import Fraction as F


def moment(a, b):
    # Integral of x^a y^b over 0 <= x <= y <= 1.
    return F(1) / ((a + 1) * (a + b + 2))


def mean(a, b):
    # x is the smaller eigenvalue. Integrate the ordered density.
    return 12 * (moment(a + 2, b) - 2 * moment(a + 1, b + 1) + moment(a, b + 2))


assert mean(0, 0) == 1
assert mean(1, 0) + mean(0, 1) == 1
success = 2 * mean(1, 0)
bell = (mean(1, 0) + mean(0, 1)) / 2 + mean(F(1, 2), F(1, 2))
assert (success, bell) == (F(2, 5), F(303, 350))
# Dropping the eigenvalue repulsion gives independent uniforms.
assert 2 * (2 * moment(1, 0)) != success
assert F(1, 2) + 2 * moment(F(1, 2), F(1, 2)) != bell
print(f"Exact return {success}, Bell fidelity {bell}")
