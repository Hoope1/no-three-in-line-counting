# Counting no-three-in-line sets via conditional ranks and layer ratios

**Markus Christian Schwankhardt** · [ORCID 0009-0008-2895-7273](https://orcid.org/0009-0008-2895-7273) · Version 1.2 · Manuscript of 22 December 2026

[Preprint](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Certificate guide](certificate/README.md)

## Result

Let X(n) count all subsets of the n × n square grid containing no three collinear points, including the empty set. Positions are counted at their given coordinates. Let M(n) count inclusion-maximal sets. The paper gives the estimate

    log X(n) ≤ (383861198950073 / 384000000000000) n log n + O(n log log n).

All logarithms are natural. Theorem 1 bounds the logarithm of each nonempty layer uniformly over sizes from 0 to 2n for n ≥ 3. It follows that X(n) = o(n!) and M(n) = o(n!). For n = 2, log log 2 is negative, X(2) = 16 and M(2) = 1. No effective threshold or conclusion about the maximum cardinality on a given board is claimed.

Theorem 1 of [Alswek's 17 December 2026 draft](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/6ef36da0d39014a62ff1b29a125eabd445d8841a/followup/count/ranks/Ranks.tex) gives coefficient 1.075 on the full board. [rStation 76, Section 3.2](https://rstation.ai/problems/no_three_in_line/papers/76) describes the earlier insertion identity and sum of log ratios. Here the last point gives a reciprocal extension count under the induced distribution of the penultimate set. Positive profiles transport the resulting terminal estimate to the start of the exposure.

## Independent reproduction

Extract the entire ZIP. Open the directory containing this file. Use Python 3.10 or later with assertions enabled and the standard library. No network, external solver, numerical optimizer or GPU is required. Run both calculation modes for the full check and the separate comparison.

    python -I -B check_files.py
    python -I -B certificate/verify.py full
    python -I -B certificate/verify.py base

The first command checks 22 files against SHA256SUMS. The full calculation covers 42 evolutions in six groups. It checks all geometric hypotheses and rebuilds the terminal rows using exact integer and rational operations. It takes several minutes. Compare the six reported upper bounds with the [table](certificate/README.md). Each successful run ends in PASS with its mode or the number of files checked.

The separate base comparison uses weight 0 alone, seven initial profiles and 768 cells. The resulting coefficient is 77218828409317 / 76800000000000, below 1.00546 but above one. The 24-weight calculation on the same initial profiles uses additional weights that exploit axis capacities. It gives a coefficient below 0.99964. The comparison changes both the weight family and the use of capacity information. It does not show that the capacity correction is necessary.

For a faster check of a strict gap use the first command below. For the main coefficient alone use the second. Both calculations are covered by full. Neither includes base.

    python -I -B certificate/verify.py short
    python -I -B certificate/verify.py main

The manuscript can be built with a standard LaTeX distribution that includes the packages listed in the source. For example, run XeLaTeX twice on main.tex from the paper directory in a separate working copy. A new compilation may differ in binary metadata. The standalone PDF supplied with the archive is byte-identical to paper/main.pdf.

## Research roles and limits

Markus Christian Schwankhardt initiated and coordinated this study. He set the goal of bringing the exponent below one for all set sizes and called for two specific checks. Does the bound imply growth slower than factorial? Can counting insertion orders bias the count of distinct sets?

OpenAI Codex contributed substantially to the mathematical arguments, implementation, internal checks, literature review and writing. Claude (Anthropic) assisted with a separate numerical calculation, the literature review and revisions to Section 1. The weight-0 comparison involved Claude and then OpenAI ChatGPT. Codex reran both certificate checks on the final archive. These checks cover the computational part of the proof. Neither an independent human assessment nor historical priority is claimed. This preprint has not undergone external peer review. The analytic proof must be assessed separately from the computation.

## Citation and release notes

Markus Christian Schwankhardt (2026). *Counting no-three-in-line sets via conditional ranks and layer ratios*. Version 1.2. Preprint with exact computational certificate. Use the DOI of this work if available.

Version 1.1 introduced the weight-0 comparison, context on earlier work and the restriction n ≥ 3. Version 1.2 presents the counting theorem on its own, clarifies the comparison and prior insertion work, and expands the explanation of the uniform errors and the fixed-branch interpolation. The coefficient, data and verification programs are unchanged from 1.1. The document date identifies the manuscript and does not specify a public release date.

[Record metadata](metadata.json) · [File inventory](FILES.tsv) · [SHA-256 checksums](SHA256SUMS) · [Licenses](LICENSE.md)
