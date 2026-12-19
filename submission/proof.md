# Exact agreement on extensive imaginary-chemical-potential data can hide a real-axis pinch

**Inference constraint for PC-008502.** Consider $h=\mu_B/T$, $z=e^h$ at fixed temperature. Does symmetry, positivity and agreement on a growing set of imaginary-axis data suffice even to detect a real pinch? Here is a counterexample in a broad class of fugacity polynomials. The pinch is first order. The example does not identify a chiral singularity or model continuum QCD.

## Statement

For each integer $N\ge100$, prescribe any nonempty list of distinct nodes $x_j=\cos\theta_j$ in $[-1,1]$ with positive multiplicities $m_j$ totaling $M\le N/100$. The list may vary with $N$. There are two symmetric real Laurent polynomials of degree $N$ in $z$, with every canonical coefficient strictly positive and both partition functions strictly positive on the imaginary $h$ axis, satisfying the following.

* Their logs and derivatives through order $m_j-1$ agree exactly at $h=i\theta_j$, through $2m_j-1$ at $x_j=\pm1$. The local log branch takes the real value there.
* Their ratio tends uniformly to one on the entire imaginary axis at an exponential rate.
* The limiting real pressures $N^{-1}\log Z$ differ. One is analytic throughout the real axis. The other has a positive real kink approached by zeros from the upper half-plane at a distance of order $1/N$.

Thus data including Taylor coefficients at zero and sampled imaginary-axis susceptibilities do not, under these hypotheses alone, certify even the presence or absence of this kind of pinch. Exact knowledge of the whole imaginary axis at each finite volume would of course determine every Laurent coefficient.

## Proof

Write $x=(z+z^{-1})/2$, $F=5+2x$. Let $T_N$ be the Chebyshev polynomial with $2T_N(x)=z^N+z^{-N}$. Let $P$ be the remainder of $T_N$ modulo $\prod_j(x-x_j)^{m_j}$. Put
$$
Z_0=F^N,\qquad
Z_1=F^N+2^N\left(z^N+z^{-N}-2P(x)\right).
$$
The prescribed agreement follows from the multiplicities of the zeros of $T_N-P$, doubled under composition with $\cosh h$ at the stationary points.

To bound coefficients let $\|\cdot\|_1$ be the sum of absolute Laurent coefficients. In the Newton interpolation expansion of $P$, each product of $k$ linear factors has norm at most $2^k$. Its divided difference coefficient is bounded by $\max_{[-1,1]}|T_N^{(k)}|/k!$ by Rolle's theorem with repeated nodes or by continuity. This maximum is attained at 1. Indeed $T_n'(\cos t)=n\sin(nt)/\sin t$ expands as a nonnegative sum of cosines by the finite geometric series. Iteration expresses every derivative in the Chebyshev basis with nonnegative coefficients. Differentiating $(1-x^2)T_N''-xT_N'+N^2T_N=0$ successively at 1 gives
$$
T_N^{(k)}(1)=\prod_{j=0}^{k-1}\frac{N^2-j^2}{2j+1}.
$$
Consequently each Newton term has norm bounded by
$$
\frac{4^k N^{2k}}{(2k)!}\le(eN/k)^{2k}
\le 300^{N/50}<(6/5)^N
$$
for $1\le k\le N/100$, using the factorial bound from integrating $\log t$ and monotonicity of $k\log(eN/k)$. The constant term is bounded by one. Hence $\|P\|_1\le N(6/5)^N$.

The perturbation has norm at most $4N(12/5)^N<3^N$, since $4N(4/5)^N<1$ from $N=100$ onward. On the imaginary axis $F\ge3$, proving positivity and uniform relative agreement. A coefficient of $Z_0$ at $|j|<M$ is at least $5^{N-|j|}\ge5^{0.99N}>3^N$ by choosing $|j|$ factors with the desired sign of the exponent. Only these coefficients could decrease, since $P$ has degree less than $M$. The extreme coefficients increase from 1 to $1+2^N$. This verifies positivity and symmetry.

On the real axis $|P|\le N(6/5)^N e^{N|h|/100}$ while $F\ge\max(5,e^{|h|})\ge 5^{0.99} e^{|h|/100}$. The interpolation correction divided by $F^N$ thus decays exponentially. The limiting pressures are
$$
p_0=\log(5+2\cosh h),\qquad
p_1=\max(p_0,\log 2+|h|).
$$
The positive crossing is $h_c=\log((5+\sqrt{29})/2)$ and the slope jump is $d=1-p_0'(h_c)>0$.

Finally set $h=h_c+w/N$. Uniformly on compact complex $w$ sets, the interpolation correction remains exponentially small relative to $F^N$, since the preceding bound on $|P|$ applies with $|\Re h|$ and $|F(h)|/F(h_c)=1+O(1/N)$. The negative exponential term is negligible there as well. Expanding the analytic log near $h_c$ gives
$$
Z_1/F^N\longrightarrow 1+\exp(dw).
$$
By Rouché's theorem on any sufficiently small circle about the simple zero $i\pi/d$, a zero approaches it in the scaled variable. Thus $Z_1$ has a zero at $h_c+i\pi/(Nd)+o(1/N)$. No zeros of $Z_0$ approach that point on the real axis.

## Relevance and limits

[Multi-point Padé work](https://arxiv.org/abs/2405.10196) and [the study at 108 MeV](https://arxiv.org/abs/2612.03935) motivate considering derivative data at imaginary chemical potential. The sensitivity of zeros to large baryon sectors has also been studied in [Lee–Yang Zeroes in the Baryon Fugacity Plane](https://www.mdpi.com/2571-712X/6/3/53). The construction above imposes exact interpolation at an extensive number of conditions even while retaining all positive canonical sectors and the same cutoff.

The statement concerns an adversarial pair of sequences, with $N$ interpreted as volume in units giving maximum charge $N$. It does not fit a specific lattice data set. No fixed local Hamiltonian, chiral scaling law or continuum limit is assumed. In particular a first-order kink does not demonstrate a critical endpoint. The construction bounds what the specified data and positivity constraints alone imply, leaving the actual chiral trajectory unresolved.
