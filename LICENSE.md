# Rights, attribution and provenance

Copyright © 2026 Markus Christian Schwankhardt, to the extent rights subsist in the original contributions.

## Text and data

The original manuscript, LaTeX source, documentation, original descriptive material and certificate inputs are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The [complete legal text](licenses/CC-BY-4.0.txt) is supplied. Attribute the author, include the title and version, link to the license and indicate changes. Cite the published record if available. Zenodo's separate [metadata policy](https://about.zenodo.org/policies/) applies to the catalogue record.

## Verification programs

The three Python files, [check_files.py](check_files.py), [certificate/verify.py](certificate/verify.py) and [certificate/geometry.py](certificate/geometry.py), are available under the [MIT License](licenses/MIT.txt). Preserve the copyright and permission notice in copies or substantial portions of the software. The distribution contains certificate checks and no production search or optimization software.

## External material

The license texts retain their own terms. Cited works and repositories are referenced only. No rights in them are offered here. The PDF contains embedded subsets of typesetting fonts. No standalone fonts, third-party solver, external codebase or Python interpreter are distributed. See the [preprint](paper/main.pdf) for attribution and [file inventory](FILES.tsv) for the item-by-item scope of each license.

## Preparation

Markus Christian Schwankhardt initiated and coordinated this study. He set the goal of bringing the exponent below one for all set sizes and called for two specific checks. Does the bound imply growth slower than factorial? Can counting insertion orders bias the count of distinct sets?

OpenAI Codex contributed substantially to the mathematical arguments, implementation, internal checks, literature review and writing. Claude (Anthropic) assisted with a separate numerical calculation, the literature review and revisions to Section 1. The weight-0 comparison involved Claude and then OpenAI ChatGPT. Codex reran both certificate checks on the final archive. These checks cover the computational part of the proof. Neither an independent human assessment nor historical priority is claimed.
