# Returning a qubit on any disclosed plane

For four named modes, the [two best designs](proof.md) disagree. Allow **every complex two-dimensional subspace** of the four modes and one encoder now attains both worst-case optima. It guarantees exact return with probability **2/5** or deterministic Bell fidelity **303/350**, depending on the decoder. Both guarantees are lower than their coordinate counterparts.

## What is disclosed

Let V embed a qubit isometrically into d dimensions, d ≥ 2. The sender supplies one state on its range, possibly entangled with a reference. The plane is fixed independently of encoder randomness. An instrument stores at most m quantum levels per outcome, 1 ≤ m ≤ d, and an unrestricted classical record. Only then does the receiver learn the plane exactly. Return the state on that plane. Using V as coordinates at decoding is equivalent, since a change of logical basis rotates input and output together.

Optimize the minimum over planes separately for two scores. On heralded success the accepted channel on the entire qubit must be a scalar times identity. Its scalar is the score. For deterministic return, score the squared overlap with the original Bell pair when its other half is untouched. Count every trial. No additional quantum system crosses storage.

## Why the same encoder wins

Refine the classical record to single Kraus operators A as in the [pair calculation](model.md). Refinement can only help. With B = A†A and G = V†BV, the optimal branch contributions, including their probabilities, are

```math
p(G)=\lambda_{\min}(G),\qquad
F(G)=\frac{\operatorname{tr}G+2\sqrt{\det G}}{4}.
```

The heralded decoder inverts AV at the amplitude of its smaller singular value, rejecting a singular branch. The deterministic decoder undoes its polar isometry on the range. Both formulas apply because replacing two columns by AV leaves that argument unchanged.

Each score is homogeneous and concave on positive semidefinite matrices. The least eigenvalue minimizes the Rayleigh quotient. For a two-by-two matrix, the square root of the determinant is the infimum of tr(HG)/2 over positive definite H of determinant one. The arithmetic-geometric mean inequality gives the bound, a multiple of the inverse attains it for invertible G, and regularization covers the boundary.

Apply the [support averaging argument](https://github.com/GoGoKo699/Delayed-Subspace-Readout/blob/6f62f8400ee8d6d9537335bf201859254823a07a/science/model.md) to either score s. Haar averaging over V makes the branch value f(B) invariant under unitary conjugation. Inside any m-plane Q containing the support of B, average the rotations of B. Writing Q also for its projector, concavity gives

```math
f(B)\leq f\left(\frac{\operatorname{tr} B}{m}Q\right)
=\frac{\operatorname{tr} B}{m}f(Q).
```

Summing uses total trace d, also for continuous records by refining the instrument's Choi density relative to its trace measure. A worst-plane guarantee cannot exceed the resulting average bound.

Use the instrument with effect density (d/m)Q against uniform m-plane measure. It integrates to identity. Retain the projected state in m coordinates and the classical plane Q. This is a measurement outcome, with input-dependent probabilities. For every fixed V, covariance gives the sharp score

```math
s_* = \frac{d}{m}\,\mathbb E_Q\,s(V^\dagger QV).
```

The expectation here uses the base measure because s already includes the branch weight. At m=1 the scores are 0 and 1/2. At m=d both equal one.

## Two levels among four

By the [complex Jacobi projection law](../references/README.md), the two unordered eigenvalues x and y of V†QV have density 6(x−y)² on the unit square when d=4 and m=2. The two endpoint exponents vanish because the projected and complementary ranks both equal two. Rescaling the square above t gives probability (1−t)⁴ that both exceed t. Integrating this tail and multiplying by two gives 2/5.

The trace contributes 1/2 to Bell fidelity. The remaining term is the mean of √(xy), which separates into elementary integrals.

```math
6\left(2\cdot\frac{2}{7}\cdot\frac{2}{3}
-2\left(\frac{2}{5}\right)^2\right)=\frac{64}{175}.
```

A finite set of coordinate projections can match these **averages**. The [classical record theorem](https://github.com/GoGoKo699/Delayed-Subspace-Readout/blob/main/science/record-size.md) proves why even countably many outcomes cannot attain either worst-plane guarantee here.

[Check the integrals](../verification/check_planes.py) · [Scientific guide](README.md) · [Overview](../README.md)
