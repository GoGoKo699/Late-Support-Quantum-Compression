# One encoder faces many possible pairs

## The promise

Label an orthonormal basis by n modes. For a pair i,j, in increasing order, identify the two corresponding basis vectors with a logical qubit. Any density matrix on that subspace is allowed, including a share of a state entangled with a reference. The apparatus accepts one specimen. A classical description of the pair reaches the decoder after storage. There is no quantum side channel. During storage at most D levels are available on each branch, with 1 ≤ D ≤ n. The classical record is free.

We optimize two separate worst-pair scores. Exact success means the accepted channel is a scalar multiple of the identity on the entire specified qubit. The score is its success probability. The deterministic score is squared overlap with a maximally entangled state when one half passes through the encoder and decoder. It includes every run. Both criteria test coherence. The deterministic score is not worst-input pure-state fidelity.

## Two formulas for a single branch

Refine the classical record to one Kraus matrix A per branch. Write v_i for column i and x_i for its squared norm. Let B be the two-column restriction and G=B†B. The sums of the full matrices A†A over branches equal identity. The branch contributions, already including probabilities, are

```math
p_{ij}=\lambda_{\min}(G),\qquad F_{ij}=\frac{x_i+x_j+2\sqrt{\det G}}{4}.
```

For exact recovery every accepted component of the identity channel must be proportional to that channel, by positivity and its rank-one Choi matrix. Its effect is bounded by G, so the smaller eigenvalue is an upper bound on its probability. Inverting B on its range with amplitude equal to its smaller singular value attains the bound. A singular B contributes zero.

For deterministic recovery let R_l be the decoder Kraus operators. The Bell contribution equals the sum of squared absolute traces of R_l B divided by four. In the singular bases of B, each trace combines two diagonal amplitudes with coefficients the two singular values. Each vector of diagonal amplitudes across l has norm at most one by trace preservation. The triangle inequality bounds the contribution by the squared sum of singular values divided by four. The inverse polar isometry attains that value. Extend the decoder arbitrarily off the column span. Squaring the sum gives the stated determinant expression.

## Making a symmetric instrument

Take any list of n unit vectors in D dimensions. Randomly permute the columns and change their signs independently. Use each resulting matrix as a Kraus operator multiplied by the square root of its ensemble weight, giving the outcome to the decoder. Summing A†A yields identity by sign averaging. This describes a single instrument, since unscaled matrices need not be physical filters. The decoder knows the realized columns. Each pair therefore gets the average of its branch formula over uniformly chosen distinct original columns. This turns the following average bounds into worst-pair equalities in the indicated cases.

Next · [Two different extremal geometries](proof.md) · [Sources](../references/README.md)
