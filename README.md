# Storing a qubit before its two modes are named

A single excitation encodes an arbitrary qubit across two of n possible modes. The receiver must compress the state before learning which pair. With D quantum levels and free classical records, what is the best recovery?

For four modes and one retained qubit the answer depends on the promise made to the user.

| Design | Chance of perfect heralded return | Deterministic Bell fidelity |
| --- | --- | --- |
| Two copies of an orthonormal basis | 2/3 | 5/6 |
| Tetrahedral directions | 1−1/√3 | (1+√(2/3))/2 |

The first design optimizes exact heralded recovery. The second optimizes deterministic Bell fidelity. No instrument attains both. More generally repeated orthogonal directions attain the exact-return bound when D divides n, and equiangular tight frames attain the fidelity bound whenever such a frame exists.

[One encoder faces many possible pairs](science/model.md) · [Two different extremal geometries](science/proof.md) · [Scientific guide](science/README.md) · [30 learning milestones](learning/README.md) · [Sources](references/README.md)

Run `python3 verification/check.py` at the repository root. See the [finite checks](verification/README.md) for requirements and expected output.

## A qubit in any two-plane

With [Delayed Subspace Readout](https://github.com/GoGoKo699/Delayed-Subspace-Readout), replace the coordinate pair by any complex two-plane disclosed after storage. Its averaging argument makes one encoder optimal for both promises, using different decoders. In four dimensions with two memory levels the worst-plane optima are **2/5** for exact return and **303/350** for Bell fidelity. Neither optimum is attained with a countable record.

[Joint calculation](science/arbitrary-planes.md) · [Finite test](verification/check_planes.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
