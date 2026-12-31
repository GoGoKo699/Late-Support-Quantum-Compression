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

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
