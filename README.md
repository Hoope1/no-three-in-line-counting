# Counting no-three-in-line sets via conditional ranks and layer ratios

**Markus Christian Schwankhardt** · [ORCID 0009-0008-2895-7273](https://orcid.org/0009-0008-2895-7273) · Version 1.4 · Manuscript of 22 December 2026

[Preprint](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Certificate guide](certificate/README.md) · [Figure 1](paper/figure-1.png) · [Exact figure data](paper/figure-1.csv)

## Result

Let X(n) count all subsets of the n × n square grid containing no three collinear points, including the empty set. Positions are counted at their given coordinates. Let M(n) count inclusion-maximal sets. The paper gives the estimate

    log X(n) ≤ (383861198950073 / 384000000000000) n log n + O(n log log n).

All logarithms are natural. Theorem 1 bounds the logarithm of each nonempty layer uniformly over sizes from 0 to 2n for n ≥ 3. It follows that X(n) = o(n!) and M(n) = o(n!). For n = 2, log log 2 is negative, X(2) = 16 and M(2) = 1. No effective threshold or conclusion about the maximum cardinality on a given board is claimed.

Section 8 adds a lower bound. It assumes Theorem 2 and Lemma 3 of [Prellberg's preprint arXiv:2612.12629v1](https://arxiv.org/abs/2612.12629v1). If they hold, every limit point of log X(n) / (n log n) lies between 0.74656 and 0.9996386. The same is true for M(n). The method follows a [draft by Alswek](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/6ef36da0d39014a62ff1b29a125eabd445d8841a/followup/count/README.md). The profile and its certificate are new.

Theorem 1 of [Alswek's 17 December 2026 draft](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/6ef36da0d39014a62ff1b29a125eabd445d8841a/followup/count/ranks/Ranks.tex) gives coefficient 1.075 on the full board. [rStation 76, Section 3.2](https://rstation.ai/problems/no_three_in_line/papers/76) describes the earlier insertion identity and sum of log ratios. The reciprocal extension identity under the size-biased law, including the correction for nonextendible sets, appears in [kiro_conic, rStation 24, version 3, Section 2](https://rstation.ai/problems/no_three_in_line/papers/24/v3). We apply this identity to capped probabilities to derive the terminal rank inequality (2), then use positive profiles to transport that inequality to the start of the exposure.

![Certified cumulative upper bound by density, with a second panel magnifying the gap at density two](paper/figure-1.png)

**Figure 1.** The curve is an upper bound on the integral in Theorem 1. The endpoint is approximately **0.999638538932482**, leaving a gap of **0.000361461067518** after rounding. The exact fractions determine the strict inequality. Section 7.4 derives the plotted curve from the certificate.

## Independent reproduction

Extract the entire ZIP. Open the directory containing this file. Use Python 3.10 or later with assertions enabled and the standard library. No network, external solver, numerical optimizer or GPU is required. Run the following commands for the full check, the separate comparison and the lower bound.

    python -I -B check_files.py
    python -I -B certificate/verify.py full
    python -I -B certificate/verify.py base
    python -I -B certificate/lower.py

The first command checks 27 files against SHA256SUMS. The full calculation covers 42 evolutions in six groups. It checks all geometric hypotheses and rebuilds the terminal rows using exact integer and rational operations. It takes several minutes. Compare the six reported upper bounds with the [table](certificate/README.md). Each successful run ends in PASS with its mode or the number of files checked. The program lower.py proves the inequalities for the density profile of Section 8 and takes a few seconds.

The separate base comparison uses weight 0 alone, seven initial profiles and 768 cells. The resulting coefficient is 77218828409317 / 76800000000000, below 1.00546 but above one. The 24-weight calculation on the same initial profiles uses additional weights that exploit axis capacities. It gives a coefficient below 0.99964. The comparison changes both the weight family and the use of capacity information. It does not show that the capacity correction is necessary.

For a faster check of a strict gap use the first command below. For the main coefficient alone use the second. Both calculations are covered by full. Neither includes base.

    python -I -B certificate/verify.py short
    python -I -B certificate/verify.py main

To reproduce the table behind Figure 1, run the following optional check. The output should begin with PASS Figure 1. It is separate from the main certificate.

    python -I -B certificate/check_curve.py

The manuscript can be built with a standard LaTeX distribution that includes the packages listed in the source. For example, run XeLaTeX twice on main.tex from the paper directory in a separate working copy, with figure-1.png beside main.tex. A new compilation may differ in binary metadata. The standalone PDF supplied with the archive is byte-identical to paper/main.pdf.

## Research roles and limits

Markus Christian Schwankhardt initiated and coordinated this study. He set the goal of bringing the exponent below one for all set sizes and called for two specific checks. Does the bound imply growth slower than factorial? Can counting insertion orders bias the count of distinct sets? He decided to add the lower bound after a separate check.

OpenAI Codex contributed substantially to the mathematical arguments, implementation, internal checks, literature review and writing. Within this project it also found a first lower bound of the type in Section 8, with value 0.74655 and another profile. Claude (Anthropic) assisted with a separate numerical calculation, the literature review and revisions to Section 1. Claude computed the profile of Section 8, wrote its checker, drafted that section and added it to version 1.3 to form version 1.4. The weight-0 comparison involved Claude and then OpenAI ChatGPT. Codex ran the certificate checks for version 1.3, prepared Figure 1 and revised the text in response to the rStation AI review of the earlier edition. Claude reran all certificate checks for version 1.4. Neither an independent human assessment nor historical priority is claimed. [rStation paper 151 v1](https://rstation.ai/problems/no_three_in_line/papers/151/v1) is the accepted Markdown edition of version 1.2. Its [AI reviewer report](https://rstation.ai/problems/no_three_in_line/papers/151/v1#review) describes the scope of the checks. The analytic proof must be assessed separately from the computation.

## Citation and release notes

Markus Christian Schwankhardt (2026). *Counting no-three-in-line sets via conditional ranks and layer ratios*. Version 1.4. Preprint with exact computational certificate. [GitHub release](https://github.com/Hoope1/no-three-in-line-counting/releases/tag/v1.4).

Version 1.4 adds the lower bound of Section 8 with its density profile, an exact checker that is independent of the other programs, and Figure 2. The former Section 8 is now Section 9. Theorem 1, the text of Sections 2 to 7, the earlier programs and the earlier input files are unchanged from [version 1.3](https://github.com/Hoope1/no-three-in-line-counting/releases/tag/v1.3).

Version 1.3 clarifies the attribution in Sections 1.1 and 2.2, supplies decimal approximations, and adds a figure, exact plotting data and an optional checker. The theorem, ten original input files and three original programs retain the values and contents of [version 1.2](https://github.com/Hoope1/no-three-in-line-counting/releases/tag/v1.2).

Version 1.1 introduced the weight-0 comparison, context on earlier work and the restriction n ≥ 3. Version 1.2 presents the counting theorem on its own, clarifies the comparison and prior insertion work, and expands the explanation of the uniform errors and the fixed-branch interpolation. The coefficient, data and verification programs are unchanged from 1.1. The document date identifies the manuscript and does not specify a public release date.

[Record metadata](metadata.json) · [File inventory](FILES.tsv) · [SHA-256 checksums](SHA256SUMS) · [Licenses](LICENSE.md)
