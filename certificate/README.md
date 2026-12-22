# Certificates for the asymptotic bounds

The [paper](../paper/main.pdf) fixes the normalization. Work from the package root with Python 3.10 or newer. Keep all input files together and leave assertions enabled. Use a standard Python installation. The programs only read files and print their results.

| Command | Data used | Exact upper bound |
|---|---|---|
| `python -I -B certificate/verify.py short` | 24 weights, 384 cells, profile 1 | 63987036167927 / 64000000000000 |
| `python -I -B certificate/verify.py main` | 24 weights, 768 cells, seven profiles | 383861198950073 / 384000000000000 |
| `python -I -B certificate/verify.py full` | 19 and 24 weights, all three resolutions | All six rows below |
| `python -I -B certificate/verify.py base` | weight 0 alone, 768 cells, seven profiles | 77218828409317 / 76800000000000 |

The default full run excludes base. Run base separately for the comparison in Section 1.1. It holds the seven initial profiles and the 768-cell mesh fixed but uses only weight 0, whose penalty is zero. Its upper bound exceeds one. The other weights and the use of axis capacities change together, so no isolated effect or necessity follows. The main proof does not depend on base. Running `python -I -B certificate/geometry.py` checks the geometric part alone. The verification is deterministic. Intermediate quantities are integers or rational numbers. The program needs neither an optimizer nor a numerical tolerance.

## Data layout

- [weights.json](inputs/weights.json) contains 24 ordered objects. Each has a polynomial order, common denominator, a vector b and a square coefficient matrix c. Divide b and c by the denominator in that object. The first index of c corresponds to the first argument of the polynomial. Divide the integer scale by 100000 to obtain the parameter a. The subdivision count is used on both axes for the norm bound.
- `profiles-M.txt` begins with N and M, where M is the number of spatial cells and N = M/4. The next seven rows are the positive integer vectors y in Section 7, in order from profile 0 through profile 6.
- `branches-J-M.txt` has 7N lines of M letters each. J is either 19 or 24, indicating the number of weights available from the beginning of the array. For profile i, time step u and cell k, use character k of line iN + u, with all indices starting at zero. Letters a to x represent 0 to 23. The index must be smaller than J. The chosen branch is fixed across that time step for that cell. The lower bound needs no optimality claim for any letter.

## Verification chain

1. [geometry.py](geometry.py) proves monotonicity of the one-dimensional penalties by subdividing Bernstein coefficients. It expands the directional projection in a Chebyshev basis and bounds the residual by the sum of absolute coefficients. The square of each polynomial is computed by ordinary bivariate convolution. The rational rectangle integrals are checked against the Legendre orthogonality identities. The program then verifies the norm bound for each weight and a rational upper bound on pi.
2. [verify.py](verify.py) reconstructs the three tangent tables directly from the polynomial data. Every floor, including a negative floor, is taken in exact arithmetic. The cube root is the largest integer whose cube is at most the scaled argument.
3. For each prefix, the checker sorts earlier root heights and splits the integral at the current height. Both endpoint computations use the supplied branch. Suffix minima make the node values monotone. The interpolation justification is in Section 7.2.
4. The final row and the initial row give cumulative ratios. The checker rounds each ratio up and takes the best certified cell cost over the specified profiles and the trivial bound. It compares with the expected rational numbers only after calculating the costs.

| Weights | Spatial cells | Time steps | Seven-profile upper bound |
|---:|---:|---:|---|
| 19 | 384 | 96 | 63999149113293 / 64000000000000 |
| 19 | 512 | 128 | 255992475610647 / 256000000000000 |
| 19 | 768 | 192 | 767968519000921 / 768000000000000 |
| 24 | 384 | 96 | 383871847077583 / 384000000000000 |
| 24 | 512 | 128 | 511820877827291 / 512000000000000 |
| 24 | 768 | 192 | 383861198950073 / 384000000000000 |

In the last row the gap below one is exactly 138801049927 / 384000000000000. All 23,296 terminal entries of the 42 evolutions were compared with an earlier implementation during preparation. That comparison was an internal check on the numerical certificate. The exchangeability, uniform estimates, transport and limiting arguments require mathematical review of the paper.

The text and input data are licensed under CC BY 4.0. The Python verification programs are licensed under MIT. See [the scope of each license](../LICENSE.md).

## Figure 1

Use the following optional check in the package root.

    python -I -B certificate/check_curve.py

It recomputes the seven terminal rows for 24 weights and 768 cells and compares all 768 winning cells with [the exact table](../paper/figure-1.csv). It checks the table underlying the [figure](../paper/figure-1.png). Run the main verifier separately to check the geometric hypotheses. No graphics package is required for either check.

The columns are the zero-based cell index k, the selected profile, the left and right endpoint integers and the cumulative numerator at the left endpoint. Profile 7 denotes the constant upper bound one. Among equal costs, choose the constant bound first, then the smaller profile index. The endpoint scale is 10^12. The last row gives only the final index and the total numerator.

For density c in [0,2), put k = floor(384c) and t = 384c − k. With columns left, right and prefix_numerator denoted by a, b and S, the plotted upper bound is (S + 2ta + t²(b − a)) / (768 × 10^12). At c = 2 use the last numerator divided by the same denominator. In particular S = 767722397900146 there, giving the reduced fraction 383861198950073 / 384000000000000. The curve bounds the integral from above. Its rounded image is for illustration.

The new table and the check are derived solely from the public certificate. The original geometry and evolution programs and all ten certificate input files are unchanged from version 1.2.

## Lower bound

Run the checker for Section 8 in the package root.

    python -I -B certificate/lower.py

The program is independent of the others. It reads [density.json](inputs/density.json). Row i of `upper_triangle` lists the coefficients of P_2i(u) P_2j(w) for j = i, ..., 16, to be divided by the denominator. The matrix is symmetric. Both coordinates run from -1 to 1.

The checker converts the profile to powers and proves 0 < rho < 4, the bounds below two for axis and diagonal segments and B < 8/5 by bisection of Bernstein forms. It computes J exactly in two ways and uses a rational lower bound for pi. The certified lower coefficient exceeds 0.74656. The step from these facts to a count needs Theorem 2 and Lemma 3 of arXiv:2612.12629v1 and the proof in Section 8.
