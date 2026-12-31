"""Exhaust all branches of two four-mode instruments and all named pairs."""
import numpy as np
from itertools import permutations, product, combinations
from math import sqrt, factorial


def check(frame, p, f):
    total = np.zeros((4, 4), dtype=complex)
    pairs = list(combinations(range(4), 2))
    score = np.zeros((6, 2))
    for order in permutations(range(4)):
        for signs in product([-1, 1], repeat=4):
            A = frame[:, list(order)]*signs/sqrt(16*factorial(4))
            total += A.conj().T@A
            for j, pair in enumerate(pairs):
                B = A[:, pair]
                u, s, v = np.linalg.svd(B)
                decoder = v.conj().T @ u.conj().T
                score[j, 1] += abs(np.trace(decoder@B))**2/4
                if s[1] > 1e-12:
                    filt = s[1]*np.linalg.inv(B)
                    assert np.linalg.norm(filt, 2) <= 1+1e-12
                    assert np.linalg.norm(filt@B-s[1]*np.eye(2)) < 1e-12
                    score[j, 0] += s[1]**2
    assert np.linalg.norm(total-np.eye(4)) < 1e-12
    assert np.max(abs(score-[p, f])) < 1e-12
    print(f"All six pairs: acceptance {p:.8f}, Bell fidelity {f:.8f}")


check(np.tile(np.eye(2), (1, 2)), 2/3, 5/6)
tetra = np.array([[1, 0]]+[[1/sqrt(3), sqrt(2/3)*np.exp(2j*np.pi*k/3)]
                           for k in range(3)]).T
check(tetra, 1-1/sqrt(3), (1+sqrt(2/3))/2)
