# Two different extremal geometries

Let n ≥ 2. Both upper bounds below hold for arbitrary instruments. Continuous records can be treated by integrating the branch inequalities against the trace measure of the positive Choi measure. Each matrix density can be Kraus-refined within the same output dimension.

## Perfect return favors repeated directions

For nonzero columns write u_i for their unit directions and c for the absolute inner product of u_i and u_j. A two-column linear combination cancelling the component of the shorter column parallel to the longer one has output squared norm min(x_i,x_j)(1−c²) before input normalization. Its coefficient vector has norm at least one. Thus

```math
p_{ij}\le\min(x_i,x_j)(1-c^2).
```

Zero columns contribute zero. Integrate over positive thresholds t, retaining the r=r(t) columns whose squared norms are at least t. Their frame operator is the sum of the r unit outer products. It has trace r and rank at most D. Its squared Hilbert–Schmidt norm, the trace of its square, is the sum of all squared overlaps and is at least r²/D by Cauchy–Schwarz. Accordingly

```math
\sum_{i\ne j}p_{ij}\le(1-1/D)\int_0^\infty r(t)^2\,dt.
```

Bound r² by nr and integrate r to obtain the sum of squared column norms. That sum across branches equals n. Dividing by n(n−1) bounds the worst-pair probability by

```math
A=\frac{n(D-1)}{D(n-1)}.
```

When D divides n, repeat each of D orthonormal directions equally often and use the symmetric instrument. Different directions allow perfect inversion and a collision gives zero acceptance. Their mean is exactly A.

For D greater than one, equality forces all column norms equal in every nonzero refined branch, since r²=nr almost everywhere. With equal norms, the smaller eigenvalue divided by their common squared norm is 1−c. Equality with the bound 1−c² requires c equal to zero or one. The frame operator must also be scalar, forcing equal repetition of orthogonal directions.

## Bell fidelity favors equally separated directions

Let M=AA† and t=tr(M). Cauchy–Binet, or expanding both traces, gives

```math
\sum_{i\ne j}\det G_{ij}=t^2-\mathrm{tr}(M^2)\le t^2(1-1/D).
```

Averaging square roots over ordered distinct pairs gives at most the square root of the average determinant. Summing over branches uses the sum of t equal to n. The linear terms of the branch fidelity contribute 1/2, yielding

```math
F_{\min}\le\frac{1+\sqrt A}{2}.
```

Equality is attained by the symmetric instrument from any unit-norm equiangular tight frame of n vectors in complex D-space. Tightness means the sum of their outer products is n/D times identity, and equiangularity means constant absolute overlap for distinct columns.

For D above one equality requires each nonzero branch to be tight up to scaling and all its pair determinants equal. Summing those determinants over j for fixed i gives t x_i minus the quadratic form of M on v_i, hence t x_i(1−1/D). Thus column norms are equal and so are absolute overlaps. When 1 < D < n this geometry cannot be a set of equally repeated orthogonal directions. No one encoder can saturate both bounds in that range.

## Four modes

Take D=2. The repeated basis gives acceptance 2/3 and fidelity 5/6. A tetrahedral frame uses the first coordinate vector and the three vectors

```math
\left(1/\sqrt{3},\,\sqrt{2/3}\,e^{2\pi i k/3}\right),\qquad k=0,1,2.
```

All pair overlaps have magnitude 1/√3 and the outer products sum to twice the identity. This yields the two other table entries. The two designs certify both optima here. Neither argument assumes that equiangular tight frames exist in all dimensions or identifies all optima when the corresponding bound is unattainable.

[One encoder faces many possible pairs](model.md) · [Reproduction](../verification/README.md) · [Sources](../references/README.md)
