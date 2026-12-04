# ASSIST.md — Working guide and pre-release audit

For future editions (clean audited release, "Second Edition") and for AI/human assistants
working in this repository. Read this before editing anything.

## 1. Ground rules

1. **Convention.** The report uses the **Modified (Craig) DH** convention:
   $A_i=\mathrm{Rot}(x,\alpha_{i-1})\,\mathrm{Trans}(x,a_{i-1})\,\mathrm{Rot}(z,\theta_i)\,\mathrm{Trans}(z,d_i)$.
   Left hand = index finger on $x_{i-1}$ → $\alpha_{i-1}$ (step 1), $a_{i-1}$ (step 2).
   Right hand = thumb on $z_i$ → $\theta_i$ (step 3), $d_i$ (step 4). Never mix in Standard-DH rows without the conversion
   (Standard row $i$ $(\theta_i,d_i,a_i,\alpha_i)$ → Modified row $i$ $(\theta_i,d_i,a_{i-1},\alpha_{i-1})$, $a_0=\alpha_0=0$, plus a tool row $(a_n,\alpha_n)$).
2. **Honest framing is non-negotiable.** It is a pedagogical mnemonic, not a theorem, not a proof, not a replacement for
   homogeneous transforms, and it neither places frames nor fixes signs. Do not strengthen these claims.
3. **Signs** come from the right-hand rule on the chosen axis directions — never from the curl of the drawn left hand.
4. **Numbers come from code.** Never hand-edit a matrix entry or a "✓". Change the table, re-run
   `python3 scripts/verify_kinematics.py`, and copy the result.
5. **No fabrication.** No invented DOI, test log, citation, checksum or permission. Pending items stay marked `TODO`.
6. **IP.** Everything is © Mohammad AbuElyan / MAE Academy, All Rights Reserved. Do not copy, publish or feed the
   Materials into other works/services without the author's written permission. Keep the attribution line in any
   authorized derivative. Do not add an open-source licence unless the author explicitly decides to.
7. **Privacy.** Do not add personal contact details (email, address) to the repo unless the author supplies them for that purpose.
8. **Notation.** Use $a_{i-1},\alpha_{i-1}$ (link constants of the previous link) with $\theta_i,d_i$; in prose, "$a_2$" means the
   constant that sits in row 3 of a Modified table. Say so whenever a link-length symbol is used outside a table.

## 2. Repository map

| Path | Purpose |
|---|---|
| `README.md`, `LICENSE`, `CITATION.cff` | Public face, rights, citation metadata |
| `report/` | Final audited PDF only (see `report/README.md`) |
| `figures/` | Figure sources/exports + inspection standard + provenance table |
| `scripts/verify_kinematics.py` | Independent numerical verification (48 checks at time of writing) |
| `tools/generate_scaffold.py` | Recreates the scaffold files; edit it if you change a scaffold file, or the next `--force` run reverts you |

## 3. Pre-release audit checklist (blocking unless marked *minor*)

Items marked **(observed)** were noticed while reading the 24-page draft dated 4 Dec 2026; confirm each at full resolution
before changing anything. Items marked **(standing)** are checks to repeat on every export.

### 3.1 Verification table (Table 8, p. 23)

- [ ] **(standing)** No blank result cell: all 35 rows carry a result mark in the final export (the reviewed render showed all 35 filled).
- [ ] **(observed)** Row 33 refers to "**Figure 11a**", but Figure 11 is Example 2, joint 1. The end-on flip is in **Figure 24(a)**. Fix the cross-reference.
- [ ] **(standing)** Row count still equals the number in the caption ("35 checks; all passed") after any edit.
- [ ] Decide whether to publish the **original** script that produced Table 8. `scripts/verify_kinematics.py` is an independent
      re-implementation with its own numbering; do not describe it as the script behind Table 8 unless it is made to be.
- [ ] *minor* Optional upgrade for a later edition: a symbolic proof of the closed forms (the report notes SymPy was unavailable and the proof is numerical).

### 3.2 Matrices, tables and subscripts

- [ ] Re-derive every printed matrix from its DH table; confirm with `scripts/verify_kinematics.py` (it checks $A_i$ and $T$ of Examples 2–4 at the printed precision).
- [ ] Table 4 (starred joint variables `60°*`, `1.5*`): the footnote/legend states what `*` means.
- [ ] Table 7 / Example 4: prose uses $a_1=0.5,\ a_2=0.4$, while the table lists them in the $a_{i-1}$ column of rows 2 and 3. Add one clarifying sentence (see rule 8).
- [ ] Example 4 uses $\varphi=\theta_1+\theta_2-\theta_4$ and $d_1-d_3-d_4$: confirm sign of $\theta_4$ (rotation about the *downward* $z_4$) is explained once, consistently, in text and Figures 22, 23(a), 28.
- [ ] **(observed)** Tip coordinates are quoted at mixed precision (`1.0472, 1.17615` in text; `1.1761` in the matrix; `1.047, 1.176` in Figure 10). Pick one rounding policy for all places.
- [ ] Subscript/superscript typography: $x_i^{(0)}$, $y_2'$, $z_2'$, $z_{i-1}$ render correctly in print and PDF text extraction.
- [ ] *minor* Date style in the title block: "4 dec 2026" → "4 Dec 2026".

### 3.3 Figures (clean-up and inspection)

Apply `figures/README.md` to every figure. Specific items observed:

- [ ] **(observed)** Figure 21: labels around frame {3} overlap and read ambiguously (`y2 = −y2`-like text). Caption says $y_3=-y_2'$ and $z_3=-z_2'$; the on-figure text must say exactly that, with primes.
- [ ] **(observed)** Figure 14: crowded labels near frame {1} (`z1 = z0`, `a2 = 0.8`) and around {3}/{4}; separate them.
- [ ] **(observed)** Figure 2 (panels a–d): axis/value labels are very small; enlarge or redraw for print.
- [ ] **(observed)** Per-joint hand diagrams (Figures 6–8, 11–13, 16–19, 25–28): the left-hand panels carry generic labels
      (`z_{i-1}`, `x_i^{(0)}`, `θ_i`) at tiny size; confirm legibility, and that the generic schematic hands are not mistaken for the specific values shown on the right.
- [ ] Figures 4, 9, 14, 20–22 (3-D models): the tip equals the tabulated position (the report says code asserts this); keep the generating code or at least its assertions with the sources.
- [ ] No stray text, leftover guide lines, clipped arrows or labels hidden behind geometry in any figure.
- [ ] Rotation arcs: every arc's sense matches the sign of its parameter under the right-hand rule (especially Figures 3(d), 22, 23(a), 24, 28).

### 3.4 Alignment between text, tables and diagrams

For each example confirm *table ↔ hand mapping ↔ figures ↔ matrices ↔ closed form ↔ numeric result* agree:

| Example | Table | Figures | Matrices / result |
|---|---|---|---|
| 1 single-joint | 4 | 4, 5, 6, 7, 8 | $A_1$(a), (b), (c) |
| 2 planar RR | 5 | 9, 10, 11, 12, 13 | $T_{03}$, $P=(1.0472,\,1.17615)$ |
| 3 RRR arm | 6 | 14–19 | $T_{04}$, $P=(0.99181,\,0.57262,\,0.91039)$ |
| 4 SCARA RRPR | 7 | 20–28 | $T_{04}$, $P=(0.53654,\,0.63637,\,0.15)$ |

- [ ] Every figure and table is referenced in the text, numbering is sequential, "Layout as in Figure 6" pointers are still correct after renumbering.
- [ ] Section/table/figure cross-references all resolve (the Figure 11a error above shows renumbering can leave stale ones).
- [ ] Terminology is consistent: "common normal", "link twist", "link length", "thumb tip", "index finger", "tool row".
- [ ] The abstract's claims (four examples, Standard conversion, independent verification) match the body.

### 3.5 Originality, sources and IP (blocking for public release)

- [ ] **Hand illustration provenance.** Section 7 states the hands in Figures 1–2 come from a *supplied* illustration. Record
      its author and licence in `figures/README.md`; if redistribution is not cleared, replace it or exclude it from the public repo.
- [ ] **Prior-art check.** The text calls the rule "an original teaching device of this report". Before release, search for existing
      DH hand mnemonics/teaching aids; keep or soften "original" accordingly. Do not claim priority you have not checked.
- [ ] Spot-check the four references (edition, year, publisher, pages) against the physical sources.
- [ ] Logo and brand marks: confirm intended reuse terms.
- [ ] Add the official permission-contact channel to `README.md` and `LICENSE` (currently `TODO`).

### 3.6 Release mechanics

- [ ] Final audited PDF → `report/MAE_Two_Hand_Rule_Report.pdf`; checksum recorded.
- [ ] `python3 scripts/verify_kinematics.py` passes on the release commit (paste the real output into the release notes, do not paraphrase).
- [ ] Git tag (e.g. `v1.0.0`), then mint DOI (Zenodo GitHub integration or manual upload) — **only then** fill in `doi` in `CITATION.cff` and the DOI row in `README.md`.
- [ ] Validate `CITATION.cff` (e.g. with the `cffconvert --validate` tool) after editing.
- [ ] Decide public vs private repository with the licence in mind (see platform notice in `LICENSE`).

## 4. Ideas for a Second Edition (candidates, not commitments)

- Symbolic verification of closed forms; publish the original verification script.
- Exercises with solutions; a 6-DOF arm with spherical wrist; a prismatic-heavy example (Cartesian/gantry).
- A mirrored "Standard-DH two-hand rule" (thumb on $z_{i-1}$) presented separately, never mixed with this one.
- Degenerate cases (parallel/intersecting axes) with explicit frame-placement guidance.
- Print-ready figure set at fixed sizes; accessibility (alt text, colour-blind-safe palette).

## 5. Workflow for any edit

1. Read `README.md` §"What this is" and §1 above.
2. Change the source (report/figure/script) → re-run `scripts/verify_kinematics.py`.
3. Walk §3 for every touched item; tick boxes only after checking the actual output.
4. If you touched a scaffold file, mirror the change in `tools/generate_scaffold.py`.
5. Commit with a message that states what was verified and how; never claim a check that was not run.
