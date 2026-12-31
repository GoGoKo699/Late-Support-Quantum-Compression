# Learning route

[Scientific guide](../science/README.md) · [Examples to reproduce](../verification/README.md)

## Reading bridge

Use [John Watrous, The Theory of Quantum Information, 2018 pre-publication edition](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

- **2.2.2** — Use Kraus matrices to describe compression with a retained classical label.
- **3.2.1** — Track fidelity against a pure maximally entangled target and square the root-fidelity convention.

An input on two named modes is a qubit. Before the names arrive, however, the encoder acts on all n possible basis vectors. Its columns must work in every pair. For each pair the smaller singular value controls exact reversal, while a Bell test sees the sum of both singular values. The new optimization concerns how to choose a common collection of columns for these two different tasks.

For the separate arbitrary-plane problem, use Watrous §2.2.2 to replace a pair of columns by the restriction of a Kraus operator to an isometric copy of the qubit. Section 3.2.1 explains why a pure Bell target leads to an overlap. Average the unnormalized scores before taking the worst case.

## Background and preliminaries

The first 10 milestones build the language of the experiment. The remaining 20 follow its argument through the operational conclusion. Each step builds on the preceding one unless earlier steps are listed separately.

### M01 · What does a mode pair encode?

A coherent superposition across two basis modes is one logical qubit with arbitrary amplitudes.

Starting point · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M02 · Who knows the pair?

The encoder acts before disclosure. The decoder can tailor its map to the two promised modes.

Builds on M01 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M03 · Why test a reference?

An output can reproduce classical populations and still lose the phase shared with a remote system.

Builds on M02 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M04 · What limits the memory?

Only the quantum output dimension on each branch is charged. A classical outcome may specify that branch.

Builds on M02, M03 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M05 · What are the encoder columns?

They are unnormalized images of basis excitations. Squared norms are branch probabilities for basis inputs.

Builds on M04 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M06 · How is a pair restricted?

Extract the two relevant columns and form their Gram matrix, which determines the singular values.

Builds on M05 · [3.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M07 · What is exact heralding?

The accepted map must preserve every logical state and its correlations with a common success probability.

Builds on M06 · [3.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M08 · What does the Bell score ask?

Use the squared overlap with a maximally entangled target, retaining all outcomes in a deterministic experiment.

Builds on M07 · [3.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M09 · Why can scores add across branches?

Subnormalized states carry their branch probabilities and the target projection is linear.

Builds on M04, M07, M08 · [3.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

### M10 · What is the central constraint?

All pair decoders may differ, but their two-column matrices must arise from one physical instrument.

Builds on M05, M06, M09 · [3.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [One encoder faces many possible pairs](../science/model.md)

## Narrative and innovation

### M11 · Why refine a classical outcome?

Giving a Kraus index to the decoder can only improve performance and retains the same quantum dimension.

Builds on M10 · [One encoder faces many possible pairs](../science/model.md)

### M12 · What property of identity forces exactness branch by branch?

Positive components of a rank-one Choi matrix have no support outside that same line.

Builds on M11 · [One encoder faces many possible pairs](../science/model.md)

### M13 · Which input restricts exact success?

The least transmitted singular direction bounds the common scalar of an accepted identity map.

Builds on M06, M12 · [One encoder faces many possible pairs](../science/model.md)

### M14 · How can this bound be attained?

Invert the filter on its image and attenuate by its smallest singular value so the recovery is a contraction.

Builds on M13 · [One encoder faces many possible pairs](../science/model.md)

### M15 · How does Bell fidelity use the inverse polar map?

Apply the inverse orientation while keeping both unequal singular amplitudes. Their sum enters the Bell amplitude.

Builds on M14 · [One encoder faces many possible pairs](../science/model.md)

### M16 · Why cannot extra decoder outcomes help?

Trace preservation bounds each vector of diagonal entries. The triangle inequality bounds the sum of squared traces.

Builds on M08, M15 · [One encoder faces many possible pairs](../science/model.md)

### M17 · How does a column list define an instrument?

Averaging column signs cancels off-diagonal terms while unit columns normalize every diagonal term.

Builds on M16 · [One encoder faces many possible pairs](../science/model.md)

### M18 · Why permute the columns as well?

Each promised pair samples every pair of original columns uniformly, equating worst-pair and average scores.

Builds on M10, M17 · [One encoder faces many possible pairs](../science/model.md)

### M19 · How can a pair be made hard to reverse?

Cancel the component of the shorter vector parallel to the longer one. The remaining norm bounds exact recovery.

Builds on M13, M18 · [Two different extremal geometries](../science/proof.md)

### M20 · Why integrate over thresholds?

The minimum of two column weights is the length of the interval on which both columns survive.

Builds on M19 · [Two different extremal geometries](../science/proof.md)

### M21 · What counts the total overlap?

The trace of the squared frame operator adds all squared inner products, including diagonal terms.

Builds on M20 · [Two different extremal geometries](../science/proof.md)

### M22 · How does dimension enter?

At fixed trace, spreading the operator across D equal eigenvalues minimizes its sum of squared eigenvalues.

Builds on M20, M21 · [Two different extremal geometries](../science/proof.md)

### M23 · Why must extremal column lengths agree?

Saturating the threshold count requires every nonempty selection to include all n columns.

Builds on M22 · [Two different extremal geometries](../science/proof.md)

### M24 · What are the best exact directions?

Equal weights force pair overlaps to be either zero or one at equality. Tightness balances their repetition.

Builds on M19, M22, M23 · [Two different extremal geometries](../science/proof.md)

### M25 · How is deterministic quality measured geometrically?

The Gram determinant is squared area. Its square root enters the Bell score linearly.

Builds on M15, M16 · [Two different extremal geometries](../science/proof.md)

### M26 · What sets the total squared area?

Expanding the two trace expressions removes all diagonal pairs and gives a rank-dependent ceiling.

Builds on M25 · [Two different extremal geometries](../science/proof.md)

### M27 · How can a design maximize mean area?

Cauchy–Schwarz favors equal areas across every pair. Tightness is also required to saturate the preceding ceiling.

Builds on M26 · [Two different extremal geometries](../science/proof.md)

### M28 · Why do equal areas give equal angles here?

Sum the determinants involving a fixed column. Tightness forces its length to agree with all others.

Builds on M26, M27 · [Two different extremal geometries](../science/proof.md)

### M29 · Which four-mode tests separate the designs?

Compare the repeated basis and tetrahedron by filtering each pair and by retaining both singular amplitudes.

Builds on M14, M24, M28 · [Two different extremal geometries](../science/proof.md)

### M30 · Can one instrument attain both optima?

In intermediate dimensions the two equality conditions conflict. Four modes supply both witnesses, while other frame existence questions remain separate.

Builds on M18, M24, M28, M29 · [Two different extremal geometries](../science/proof.md)

Apply M30 again after allowing every two-plane. Check the two concavity statements and integrate the lesser eigenvalue in the [four-dimensional example](../science/arbitrary-planes.md). Explain why the coordinate equality conditions no longer decide compatibility.
