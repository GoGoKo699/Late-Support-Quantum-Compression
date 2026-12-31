# Finite checks

At the root, use Python 3.11 or later with assertions enabled. Install NumPy in a virtual environment using the pinned [requirements](requirements.txt). The calculations use complex double precision.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output

```text
All six pairs: acceptance 0.66666667, Bell fidelity 0.83333333
All six pairs: acceptance 0.42264973, Bell fidelity 0.90824829
```

Each design has 384 labeled sign and permutation branches before grouping duplicates. The test checks completeness, explicitly applies the reversal filter when nonsingular and evaluates the Bell overlap after polar decoding for every pair. Matrix tolerances are 10⁻¹². This demonstrates attainment for four modes, while the frame inequalities supply the general converses.

[Script](check.py) · [Analytical argument](../science/README.md)

## A qubit in any two-plane

Run `python3 verification/check_planes.py` from the root. The [exact integration](check_planes.py) expands the ordered density over a triangle using rational moments. It prints `Exact return 2/5, Bell fidelity 303/350` and rejects independent uniform eigenvalues. This checks the [two constants](../science/arbitrary-planes.md), assuming the Jacobi law.
