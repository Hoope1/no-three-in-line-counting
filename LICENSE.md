# Rights, attribution and provenance

Copyright © 2026 Markus Christian Schwankhardt, to the extent rights subsist in the original contributions.

## Text and data

The original manuscript, LaTeX source, documentation, original descriptive material, Figure 1, its exact data table and the certificate inputs are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The [complete legal text](licenses/CC-BY-4.0.txt) is supplied. Attribute the author, include the title and version, link to the license and indicate changes. Cite the published record if available.

## Verification programs

The five Python files, [check_files.py](check_files.py), [certificate/verify.py](certificate/verify.py), [certificate/geometry.py](certificate/geometry.py), [certificate/check_curve.py](certificate/check_curve.py) and [certificate/lower.py](certificate/lower.py), are available under the [MIT License](licenses/MIT.txt). Preserve the copyright and permission notice in copies or substantial portions of the software. The distribution contains certificate checks and no production search or optimization software.

## External material

The license texts retain their own terms. Cited works and repositories are referenced only. No rights in them are offered here. The PDF contains embedded subsets of typesetting fonts. No standalone fonts, third-party solver, external codebase or Python interpreter are distributed. See the [preprint](paper/main.pdf) for attribution and [file inventory](FILES.tsv) for the item-by-item scope of each license.

## Preparation

Markus Christian Schwankhardt initiated and coordinated this study. He set the goal of bringing the exponent below one for all set sizes and called for two specific checks. Does the bound imply growth slower than factorial? Can counting insertion orders bias the count of distinct sets? He decided to add the lower bound after a separate check.

OpenAI Codex contributed substantially to the mathematical arguments, implementation, internal checks, literature review and writing. Within this project it also found a first lower bound of the type in Section 8, with value 0.74655 and another profile. Claude (Anthropic) assisted with a separate numerical calculation, the literature review and revisions to Section 1. Claude computed the profile of Section 8, wrote its checker, drafted that section and added it to version 1.3 to form version 1.4. The weight-0 comparison involved Claude and then OpenAI ChatGPT. Codex ran the certificate checks for version 1.3, prepared Figure 1 and revised the text in response to the rStation AI review of the earlier edition. Claude reran all certificate checks for version 1.4. Neither an independent human assessment nor historical priority is claimed.
