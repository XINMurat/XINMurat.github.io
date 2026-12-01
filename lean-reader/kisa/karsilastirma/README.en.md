---
layout: evidence
title: "Long and short version: separate tracks, separate comparison"
lang: en
translation_of: README.html
---

# Long and short version: separate tracks, separate comparison

Three folders, so they do not get mixed up:

| Folder | Content | Source |
|---|---|---|
| `riemann-lean/rontgen-out/` | **Long (original) version**: map, six reading rounds, export reading, reader simulation, P01–P10 | `lean/src`, 175,187 files |
| `grh-lean/rontgen-out/` | **Short version**: map, six reading rounds (`moduller/tur-n-….md`, `okunan.tsv`), two reader rounds (`okuyucu-v1`, `okuyucu-v2`), dashboard | `lsernau/grh-lean` @ `72fead10`, `grh/` |
| `lean-karsilastirma/` (here) | Only documents that put the two side by side | outputs of the two tracks; no findings of its own |

Rules:

1. A note of one track does not cite a note of the other; evidence is always tied to a line of its own source.
2. Comparison documents cite the **frozen** outputs of the two tracks and state which round they compare.
3. "Same idea" matches are at the concept level; at the name level the only shared declarations are `Main.lean` and `Statements.lean`
   (see `ESLEME.md`).
4. None of them says anything about the correctness of the proof.

Documents:

- `ESLEME.md`: sameness of the result, name-level matching, concept table.
- `KARSILASTIRMA-TUR1.md`: open questions of the long version ↔ short version reading round 1.
- `KARSILASTIRMA-TUR2.md`: "what is taken from the literature", in the two versions.
- `KARSILASTIRMA-TUR3.md`: size/divisibility, place weights, Euler system.
- `KARSILASTIRMA-TUR4.md`: theorem B (second moment).
- `KARSILASTIRMA-TUR5.md`: computing the second moment.
- `KARSILASTIRMA-OKUYUCU.md`: reader round, long P09 ↔ short v1.
- `KARSILASTIRMA-EGIM-GRAM.md`: lattice slopes (long) ↔ Gram determinant and product formula (short).
- `KARSILASTIRMA-VANDIVER-BOLUNEBILIRLIK.md`: cohomology bound and divisibility estimates; summary of the three changed parts.
- `DEGISMEZ-KATMAN.md`: six ideas that stay the same in both versions; each with its counterpart and basis in the two versions.
- `degismez-katman-v1/`: test with a reader who reads only the abstract summary (`OZ.md`); result `SONUC.md`.
- `degismez-katman-v2/`: the same test, items are raw statements from the source code; result `SONUC.md`.
