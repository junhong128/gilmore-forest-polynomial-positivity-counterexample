# A coefficient test and an infinite family

The object in [Gilmore, Conjecture 6.9, equations (6.90)–(6.92)](https://doi.org/10.37236/10465) is the shifted, diagonally weighted row sequence. See also [preprint v2, Conjecture 6.7](https://arxiv.org/pdf/2106.00656v2#page=50). The claim requires every coefficient of every Hankel minor to be nonnegative.

## A three-by-three minor

Set z and the shifts of p, q, r, s and μ to zero. Keep the shift $u=\gamma'$ free, so $\gamma=1+u$. In the product defining the forest matrix the z-dependent part reduces to the identity. The remaining rows are the reverse Bessel numbers. In this specialization, for $n\ge1$,

$$
P_n=\sum_{j=1}^n b(n,j)x^j y^{n-j}(1+u)^{\binom j2},
\qquad b(n,j)=\frac{(2n-j-1)!}{2^{n-j}(n-j)!(j-1)!}.
$$

The first five rows of b, starting in column one, are (1), (1,1), (3,3,1), (15,15,6,1) and (105,105,45,10,1). The diagonal weight survives the specialization.

Take rows 0,1,2 and columns 1,2,3 of the Hankel matrix. Its determinant is

$$
P_1P_3P_5-P_1P_4^2-P_2^2P_5+2P_2P_3P_4-P_3^3.
$$

For the coefficient of $x^6y^3u^6$, the three column choices must be a permutation of (4,1,1). The other partitions (3,2,1) and (2,2,2) have smaller u-degree. In order, the five contributions are 30, −30, −10, 6 and 0. Their sum is **−4**. Specializing variables to zero preserves the coefficients of monomials independent of them. This disproves the stated coefficientwise condition in the full sequence.

[The calculation](check.py) expands the determinant with integer arithmetic. The coefficient of $x^6y^3$ is

$$
2+42u+102u^2+70u^3-12u^4-24u^5-4u^6.
$$

## Which finite test fails?

Gilmore reports a 5 × 5 check following the conjecture. In the usual leading Hankel matrix with indices 0 through 4, the entries range from P₀ to P₈. The minor above lies inside that matrix and uses only P₁ through P₅. By contrast, the first five rows of the underlying coefficient triangle stop at P₄. The description alone does not tell us which entries and minors the author tested.

[corner.py](corner.py) generates rows by the recurrence b(n,j) = b(n−1,j−1) + (2n−j−2)b(n−1,j), with b(1,1) = 1 and missing entries zero. This follows by substitution in the factorial formula. It expands all 100 order-three minors in that leading Hankel matrix at the specialization above. Exactly **24** have a negative coefficient. The leading order-three principal minor itself has none. In this count a minor and its transpose are separate choices of row and column sets.

A related question is [Sokal, Conjecture 6.4 with Gilmore](https://arxiv.org/pdf/2105.05583#page=47). Its q-dependent row entries and diagonal weight vary together. Here the shift of γ varies while the other shifts are fixed at zero. The calculation does not decide that two-variable conjecture.

## A family that survives deleting initial terms

Set y = 1. Choose $M\ge 2$, $k\ge 2M$ and $c=k+1-2M$. In the determinant of $(P_{c+i+j})_{0\le i,j\le M}$ consider $x^{k+M}u^{\binom k2}$. All column indices are positive. Strict convexity of the triangular-number weight forces the only contributing multiset of indices to be one k and M copies of one.

Let $a_n=b(n,1)=(2n-3)!!$, with $(-1)!!=1$. The coefficient is the sum of the cofactors of $A=(a_{c+i+j})$ multiplied entrywise by $b(c+i+j,k)$, interpreted as zero below k. Only the bottom right entry, with multiplier $k(k+1)/2$, and the two neighboring entries, each with multiplier one, contribute.

The bottom right cofactor is

$$
D=\prod_{i=0}^{M-1} 2^i i!\,(2c+2i-3)!!.
$$

Indeed, factor $a_{c+i}$ out of row i of the leading M by M minor. Column j then evaluates the monic polynomial $p_j(t)=\prod_{h=0}^{j-1}(t+2h)$ at $t_i=2c+2i-1$. The resulting determinant is the Vandermonde product. For an adjacent cofactor the last column changes from $p_{M-1}$ to $p_M$. Subtract the vanishing polynomial $\prod_i(t-t_i)$ from $p_M$. The coefficient of degree M−1 is $M(M-1)+\sum_i t_i=M(2k-2M-1)$. Terms of lower degree give repeated column combinations. Including the cofactor sign, each adjacent cofactor is therefore $-DM(2k-2M-1)$.

Thus the requested coefficient equals

$$
D\left[\frac{k(k+1)}2-2M(2k-2M-1)\right].
$$

For $M=\lfloor k/2\rfloor$ and $k\ge4$ this is $-Dk(k-3)/2$. The first two values are −4 and −30. Alternatively take $k=4M$. Now $c=2M+1$ and the bracket is $-4M(M-1)$. Taking M arbitrarily large rules out a repair by dropping finitely many initial terms. All these conclusions concern the signs of coefficients.
