#!/usr/bin/env python3
"""
generate_scaffold.py -- (re)create the initial repository scaffold for
"The MAE Two-Hand Rule -- A Kinesthetic Mental Model for Denavit-Hartenberg Parameters".

Copyright (c) 2026 Mohammad AbuElyan, MAE Academy. All rights reserved (see LICENSE).

Files written (relative to the output root):
    README.md                      project overview, honest scope, usage, DOI placeholder, attribution notice
    LICENSE                        All Rights Reserved notice
    CITATION.cff                   Citation File Format 1.2.0 (DOI intentionally pending)
    ASSIST.md                      working guide + pre-release audit checklist
    scripts/verify_kinematics.py   independent NumPy verification (Modified DH, SO(3), ordering,
                                   Standard<->Modified, worked examples)
    report/README.md               where/how to place the final audited PDF
    figures/README.md              figure naming, inspection standard, provenance table
    report/.gitkeep, figures/.gitkeep   keep the empty-by-design folders in git

Usage (works from any working directory):
    python3 tools/generate_scaffold.py                 # write into the repository root
    python3 tools/generate_scaffold.py --out DIR       # write into DIR instead
    python3 tools/generate_scaffold.py --dry-run       # show what would happen, write nothing
    python3 tools/generate_scaffold.py --force         # overwrite files that already exist

By default existing files are SKIPPED, never overwritten. The script needs only the
standard library. It does not invent DOIs, test logs or a PDF: pending items stay TODO.
"""
from __future__ import annotations

import argparse
import ast
import sys
from pathlib import Path
from typing import Dict, List

# Default output root: the repository root = parent of the folder holding this script.
DEFAULT_ROOT = Path(__file__).resolve().parent.parent

# Folders that must exist even though they hold no generated content of their own.
KEEP_DIRS = ["report", "figures"]

# --------------------------------------------------------------------------- #
# File contents (raw strings: no escaping needed for LaTeX / backslashes)
# --------------------------------------------------------------------------- #
FILES: Dict[str, str] = {}

FILES['README.md'] = r'''# The MAE Two-Hand Rule — A Kinesthetic Mental Model for Denavit–Hartenberg Parameters

> Technical report and educational whitepaper · **Mohammad AbuElyan** · **MAE Academy** · 4 Dec 2026

| Item | Status |
|---|---|
| Final audited PDF (`report/`) | **TODO – pending release** |
| DOI (e.g. Zenodo) | **TODO – not yet minted** (see [Citation and DOI](#citation-and-doi)) |
| Verification script | [`scripts/verify_kinematics.py`](scripts/verify_kinematics.py) |
| License | **All Rights Reserved** – see [`LICENSE`](LICENSE) |

---

## What this is — and what it is not

The **MAE Two-Hand Rule** is an **educational, kinesthetic mental model** for the four
Denavit–Hartenberg (DH) parameters of one joint, written for the **Modified (Craig) DH
convention**, with an exact conversion to and from the **Standard** convention.

It assigns the parameters to two hands:

| Hand | Finger on axis | Axis | Rotation (step) | Translation (step) |
|---|---|---|---|---|
| **Left** | index finger | $x_{i-1}$ (common normal) | $\alpha_{i-1}$ (1) | $a_{i-1}$ (2) |
| **Right** | thumb | $z_i$ (joint axis) | $\theta_i$ (3) | $d_i$ (4) |

Reading steps 1–4 reproduces the Modified link transform from left to right:

$$
A_i = \mathrm{Rot}(x,\alpha_{i-1})\,\mathrm{Trans}(x,a_{i-1})\,\mathrm{Rot}(z,\theta_i)\,\mathrm{Trans}(z,d_i)
$$

**Scope and honest framing**

- It is a **memory and visualization device**, not a new mathematical theorem and not a proof.
- It **does not replace** homogeneous transformation matrices; those remain the authoritative definition.
- It **does not assign coordinate frames** (the DH frame-assignment rules still apply) and **does not fix signs by itself** (signs come from the right-hand rule on the chosen axis directions).
- The formulas it organizes belong to the cited literature (Denavit & Hartenberg 1955; Craig; Spong et al.; Siciliano et al.). The report offers the *mnemonic* as a pedagogical contribution, nothing more.
- The report covers four worked examples (single-joint motions, planar 2-DOF arm, 3-DOF articulated arm, 4-DOF SCARA), each with a DH table, a hand mapping, the $A_i$/$T$ matrices and a numerical check.

## Repository layout

```
mae-two-hand-rule/
├── README.md                  this file
├── LICENSE                    All Rights Reserved (Mohammad AbuElyan / MAE Academy, 2026)
├── CITATION.cff               citation metadata (DOI field pending)
├── ASSIST.md                  working guide + pre-release audit checklist (humans and AI assistants)
├── report/                    place the final audited PDF here (see report/README.md)
├── figures/                   figure sources/exports and inspection standards (see figures/README.md)
├── scripts/
│   └── verify_kinematics.py   independent NumPy verification of the maths and worked examples
└── tools/
    └── generate_scaffold.py   bootstrap script that (re)creates the files above
```

## Usage notes

Run the independent numerical verification (any working directory; needs Python ≥ 3.8 and `numpy`):

```bash
python3 -m pip install numpy
python3 scripts/verify_kinematics.py
```

It prints a pass/fail line per check and exits non-zero if any check fails. It is a
**floating-point** verification, not a symbolic proof, and it is an independent
re-implementation (not the original script behind the report's Table 8).

To rebuild the scaffold files from scratch (existing files are kept unless `--force` is given):

```bash
python3 tools/generate_scaffold.py --dry-run
python3 tools/generate_scaffold.py            # skip files that already exist
python3 tools/generate_scaffold.py --force    # overwrite
```

## Citation and DOI

> **TODO – pending release.** A DOI (for example through Zenodo) will be minted only after the
> final audited PDF is published. No DOI exists yet; none should be quoted until it does.
> When it does: add it to `CITATION.cff`, replace this note, and tag the release.

Until then, cite as stated in [`CITATION.cff`](CITATION.cff) and credit **Mohammad AbuElyan** and **MAE Academy**.

## Attribution and permission notice

© 2026 **Mohammad AbuElyan** · **MAE Academy**. All rights reserved.

- Any reference to or discussion of this work **must credit Mohammad AbuElyan and MAE Academy** and name the **MAE Two-Hand Rule** explicitly.
- **Unauthorized reuse, redistribution, modification or publication** of the text, diagrams, figures, code or other materials in this repository — commercial or non-commercial — is **prohibited** without the author's **prior written permission**.
- Permission requests: **TODO – add an official contact channel before public release.**
- If this repository is public on GitHub, GitHub's Terms of Service let others view and fork it *on the platform*. That platform permission grants no other right.
- Third-party works (the cited references and any third-party illustration) remain their owners' property and are not covered by this notice; see `ASSIST.md` for the provenance items to resolve before release.

## References (as cited in the report)

1. Denavit, J., and Hartenberg, R. S. (1955). A kinematic notation for lower-pair mechanisms based on matrices. *Journal of Applied Mechanics*, 22(2), 215–221.
2. Craig, J. J. (2018). *Introduction to Robotics: Mechanics and Control* (4th ed.). Pearson.
3. Spong, M. W., Hutchinson, S., and Vidyasagar, M. (2020). *Robot Modeling and Control* (2nd ed.). Wiley.
4. Siciliano, B., Sciavicco, L., Villani, L., and Oriolo, G. (2009). *Robotics: Modelling, Planning and Control*. Springer.
'''

FILES['LICENSE'] = r'''Copyright (c) 2026 Mohammad AbuElyan, MAE Academy. ALL RIGHTS RESERVED.

Work:  "The MAE Two-Hand Rule -- A Kinesthetic Mental Model for
        Denavit-Hartenberg Parameters" and all materials in this repository.
Owner: Mohammad AbuElyan (author), on behalf of MAE Academy.

1. OWNERSHIP
   All text, diagrams, figures, tables, equations as presented, code, scripts,
   names, the "MAE Two-Hand Rule" designation, and other materials in this
   repository (together, the "Materials") are the original work of
   Mohammad AbuElyan / MAE Academy, except for third-party material described
   in section 5.

2. NO PERMISSION GRANTED
   No license, express or implied, is granted. No part of the Materials may be
   copied, reproduced, modified, adapted, translated, redistributed, published,
   posted, incorporated into other works, or otherwise used -- whether for
   commercial or non-commercial purposes, including teaching, courses, videos,
   publications, software and AI/ML training data sets -- without the PRIOR
   WRITTEN PERMISSION of Mohammad AbuElyan.

3. ATTRIBUTION
   Any reference to, or discussion of, the Materials that is permitted by law
   or authorized in writing must explicitly attribute Mohammad AbuElyan and
   the MAE Two-Hand Rule (and, where practicable, MAE Academy). Suggested
   credit line:

     "The MAE Two-Hand Rule, by Mohammad AbuElyan (MAE Academy)."

4. PERMISSION REQUESTS
   TODO: add the official contact channel for written permission requests
   before public release.

5. THIRD-PARTY MATERIAL
   Works cited in the Materials (for example the Denavit-Hartenberg notation
   and the textbooks listed in the report's references) and any third-party
   illustration remain the property of their respective owners and are NOT
   covered by this notice. The author claims no ownership of the underlying
   standard DH formulas; the claim is limited to the author's own expression,
   presentation and the mnemonic as described in the report.

6. PLATFORM NOTICE
   If this repository is hosted publicly on GitHub, GitHub's Terms of Service
   allow other users to view and fork it on that platform. That platform
   permission grants no right beyond it.

7. STATUTORY RIGHTS
   Nothing in this notice limits any right that applicable law grants
   independently of a license (for example limited quotation with proper
   attribution).

8. NO WARRANTY
   THE MATERIALS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
   OR IMPLIED. THEY ARE AN EDUCATIONAL AID, NOT A SUBSTITUTE FOR THE FORMAL
   HOMOGENEOUS TRANSFORMATION MATRICES, AND NOT ENGINEERING ADVICE. THE AUTHOR
   IS NOT LIABLE FOR ANY CLAIM OR DAMAGE ARISING FROM THEIR USE.
'''

FILES['CITATION.cff'] = r'''# Citation File Format 1.2.0  --  https://citation-file-format.github.io/
#
# Notes
# * At the top level CFF only allows `type: software` or `type: dataset`, so the
#   work's real type (`report`) is declared in `preferred-citation` below.
# * No DOI exists yet. The `doi` fields are intentionally commented out; do NOT
#   invent one. Uncomment after the DOI is minted (TODO: pending release).
cff-version: 1.2.0
message: >-
  If you refer to this work, please cite it using the metadata in this file and
  credit Mohammad AbuElyan and MAE Academy. Reuse of any material requires
  prior written permission (see LICENSE).
title: "The MAE Two-Hand Rule — A Kinesthetic Mental Model for Denavit–Hartenberg Parameters"
authors:
  - family-names: "AbuElyan"
    given-names: "Mohammad"
    affiliation: "MAE Academy"
date-released: 2026-12-04
abstract: >-
  A technical report and educational whitepaper presenting the MAE Two-Hand
  Rule, a kinesthetic mnemonic for the four Denavit–Hartenberg parameters of a
  joint in the Modified (Craig) convention: the left hand (index finger on the
  common normal x_{i-1}) carries alpha_{i-1} and a_{i-1}; the right hand (thumb
  on the joint axis z_i) carries theta_i and d_i. The rule is a pedagogical aid
  that organizes the link transform A_i = Rot(x,alpha_{i-1}) Trans(x,a_{i-1})
  Rot(z,theta_i) Trans(z,d_i); it does not replace homogeneous transformation
  matrices and claims no new mathematical result. Sign conventions, an exact
  Standard/Modified conversion and four worked examples with numerical
  verification are included.
keywords:
  - Denavit-Hartenberg
  - robot kinematics
  - modified DH convention
  - mnemonic
  - robotics education
repository-code: "https://github.com/mae-academy/mae-two-hand-rule"
# doi: "TODO-pending-release"   # <- replace with the real DOI string (e.g. 10.xxxx/...) once minted
preferred-citation:
  type: report
  title: "The MAE Two-Hand Rule — A Kinesthetic Mental Model for Denavit–Hartenberg Parameters"
  authors:
    - family-names: "AbuElyan"
      given-names: "Mohammad"
      affiliation: "MAE Academy"
  institution:
    name: "MAE Academy"
  year: 2026
  month: 12
  notes: "Technical report and educational whitepaper, 4 December 2026. DOI pending release."
  # doi: "TODO-pending-release"
'''

FILES['ASSIST.md'] = r'''# ASSIST.md — Working guide and pre-release audit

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
'''

FILES['scripts/verify_kinematics.py'] = r'''#!/usr/bin/env python3
"""
verify_kinematics.py -- independent numerical checks for the MAE Two-Hand Rule.

Project : The MAE Two-Hand Rule (Modified / Craig Denavit-Hartenberg convention)
Author  : Mohammad AbuElyan, MAE Academy
Rights  : Copyright (c) 2026 Mohammad AbuElyan. All rights reserved (see ../LICENSE).

What this script does
---------------------
It rebuilds the DH machinery from scratch with NumPy (elementary 4x4 primitives
only) and checks, with a seeded RNG so every run is deterministic:

  A. Modified-DH link transform: closed form == Rot(x,alpha) Trans(x,a) Rot(z,theta) Trans(z,d),
     and the product is "left hand first, right hand second".
  B. Rotation blocks are in SO(3): R R^T = I, det R = +1.
  C. Sign conventions (+theta about +z is counter-clockwise; alpha = +/-90 deg
     twists; reversed axes via Rodrigues' formula; Trans(z,-d) = Trans(z,d)^-1).
  D. Ordering: the two same-axis pairs commute, the Modified product does NOT
     commute with the reversed product, and swapping the hands changes the result.
  E. Standard <-> Modified conversion gives the same end-effector transform.
  F. The poses of the report's four worked examples, compared both with
     independent geometric constructions and with the numbers printed in the report.

What this script is NOT
-----------------------
* It is a floating-point (numerical) verification, not a symbolic proof.
* It is an independent re-implementation. It is not the original script that
  produced the report's Table 8, and its check numbering is its own.
* Report values are compared at the precision printed in the report
  (REPORT_ATOL below). A FAIL there means "the report text and the maths
  disagree" -- inspect it; do not loosen the tolerance to silence it.

Usage (any working directory):
    python scripts/verify_kinematics.py [--seed N] [--samples N]
Exit status: 0 if every check passes, 1 otherwise.
Requires: Python >= 3.8, numpy.
"""
from __future__ import annotations

import argparse
import sys
import traceback
from dataclasses import dataclass
from functools import reduce
from pathlib import Path
from typing import Callable, List, Sequence, Tuple

import numpy as np

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #
DEFAULT_SEED = 20261204      # report date; any fixed value keeps runs deterministic
DEFAULT_SAMPLES = 2000       # random configurations per randomized check
EXACT_ATOL = 1e-12           # double-precision identities
REPORT_ATOL = 1e-4           # tolerance for numbers printed (rounded) in the report

Row = Tuple[float, float, float, float]   # Modified row: (alpha_{i-1}, a_{i-1}, theta_i, d_i)
SRow = Tuple[float, float, float, float]  # Standard row: (theta_i, d_i, a_i, alpha_i)

deg = np.deg2rad


# --------------------------------------------------------------------------- #
# Elementary homogeneous transforms (the only building blocks used)
# --------------------------------------------------------------------------- #
def rot_x(angle: float) -> np.ndarray:
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1.0]])


def rot_z(angle: float) -> np.ndarray:
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]])


def trans_x(dist: float) -> np.ndarray:
    T = np.eye(4)
    T[0, 3] = dist
    return T


def trans_z(dist: float) -> np.ndarray:
    T = np.eye(4)
    T[2, 3] = dist
    return T


def chain(mats: Sequence[np.ndarray]) -> np.ndarray:
    """Ordered product M1 M2 ... Mn (identity for an empty list)."""
    return reduce(np.matmul, mats, np.eye(4))


def rodrigues(axis: Sequence[float], angle: float) -> np.ndarray:
    """3x3 rotation about an arbitrary axis (independent of rot_x / rot_z)."""
    k = np.asarray(axis, dtype=float)
    k = k / np.linalg.norm(k)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(angle) * K + (1 - np.cos(angle)) * (K @ K)


# --------------------------------------------------------------------------- #
# Modified (Craig) and Standard DH link transforms
# --------------------------------------------------------------------------- #
def mdh(alpha_prev: float, a_prev: float, theta: float, d: float) -> np.ndarray:
    """Modified DH: Rot(x,alpha_{i-1}) Trans(x,a_{i-1}) Rot(z,theta_i) Trans(z,d_i)."""
    left_hand = rot_x(alpha_prev) @ trans_x(a_prev)    # steps 1, 2: index finger on x_{i-1}
    right_hand = rot_z(theta) @ trans_z(d)             # steps 3, 4: thumb on z_i
    return left_hand @ right_hand


def mdh_closed_form(alpha_prev: float, a_prev: float, theta: float, d: float) -> np.ndarray:
    """Closed form of the Modified link transform (report, Section 2)."""
    ct, st = np.cos(theta), np.sin(theta)
    ca, sa = np.cos(alpha_prev), np.sin(alpha_prev)
    return np.array([
        [ct,      -st,      0.0, a_prev],
        [st * ca, ct * ca, -sa,  -sa * d],
        [st * sa, ct * sa,  ca,   ca * d],
        [0.0,     0.0,      0.0,  1.0],
    ])


def sdh(theta: float, d: float, a: float, alpha: float) -> np.ndarray:
    """Standard DH: Rot(z,theta_i) Trans(z,d_i) Trans(x,a_i) Rot(x,alpha_i)."""
    return rot_z(theta) @ trans_z(d) @ trans_x(a) @ rot_x(alpha)


def modified_chain(rows: Sequence[Row]) -> np.ndarray:
    return chain([mdh(*r) for r in rows])


def standard_chain(rows: Sequence[SRow]) -> np.ndarray:
    return chain([sdh(*r) for r in rows])


def standard_to_modified(rows: Sequence[SRow]) -> List[Row]:
    """
    Standard row i (theta_i, d_i, a_i, alpha_i) -> Modified row i
    (alpha_{i-1}, a_{i-1}, theta_i, d_i) with a_0 = alpha_0 = 0, plus one fixed
    tool row (alpha_n, a_n, 0, 0) built from the last Standard row.
    """
    n = len(rows)
    out: List[Row] = []
    for i in range(n):
        alpha_prev, a_prev = (0.0, 0.0) if i == 0 else (rows[i - 1][3], rows[i - 1][2])
        out.append((alpha_prev, a_prev, rows[i][0], rows[i][1]))
    out.append((rows[-1][3], rows[-1][2], 0.0, 0.0))     # tool row
    return out


def modified_to_standard(rows: Sequence[Row], has_tool_row: bool) -> List[SRow]:
    """Inverse of standard_to_modified. Requires alpha_0 = a_0 = 0 in the first row."""
    if abs(rows[0][0]) > 0 or abs(rows[0][1]) > 0:
        raise ValueError("first Modified row must have alpha_0 = a_0 = 0 to convert to Standard")
    n = len(rows) - (1 if has_tool_row else 0)
    out: List[SRow] = []
    for i in range(n):
        if i + 1 < len(rows):
            alpha_i, a_i = rows[i + 1][0], rows[i + 1][1]
        else:                                           # no tool row: a_n = alpha_n = 0
            alpha_i, a_i = 0.0, 0.0
        out.append((rows[i][2], rows[i][3], a_i, alpha_i))
    return out


# --------------------------------------------------------------------------- #
# Tiny check framework
# --------------------------------------------------------------------------- #
@dataclass
class Result:
    group: str
    name: str
    passed: bool
    detail: str


CHECKS: List[Tuple[str, str, Callable[["Ctx"], Tuple[bool, str]]]] = []


class Ctx:
    """Shared context: seeded RNG + sample count."""

    def __init__(self, seed: int, samples: int):
        self.rng = np.random.default_rng(seed)
        self.samples = samples

    def angles(self, n: int) -> np.ndarray:
        return self.rng.uniform(-np.pi, np.pi, n)

    def lengths(self, n: int) -> np.ndarray:
        return self.rng.uniform(-2.0, 2.0, n)


def check(group: str, name: str):
    def deco(fn):
        CHECKS.append((group, name, fn))
        return fn
    return deco


def err(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.max(np.abs(np.asarray(a) - np.asarray(b))))


def close(a, b, atol: float) -> Tuple[bool, str]:
    e = err(a, b)
    return e <= atol, f"max |error| = {e:.2e} (tol {atol:.0e})"


# --------------------------------------------------------------------------- #
# A. Modified-DH link transform
# --------------------------------------------------------------------------- #
@check("A  Link transform", "closed form == Rot(x,alpha)Trans(x,a)Rot(z,theta)Trans(z,d) (random)")
def _(ctx):
    n = ctx.samples
    al, a, th, d = ctx.angles(n), ctx.lengths(n), ctx.angles(n), ctx.lengths(n)
    worst = max(err(mdh(*p), mdh_closed_form(*p)) for p in zip(al, a, th, d))
    return worst <= EXACT_ATOL, f"{n} random sets, max |error| = {worst:.2e}"


@check("A  Link transform", "A_i = (left hand: Rot(x,alpha)Trans(x,a)) . (right hand: Rot(z,theta)Trans(z,d))")
def _(ctx):
    al, a, th, d = 0.9, 0.5, 0.7, 0.3
    L = rot_x(al) @ trans_x(a)
    R = rot_z(th) @ trans_z(d)
    return close(mdh(al, a, th, d), L @ R, EXACT_ATOL)


@check("A  Link transform", "last row is [0 0 0 1]; translation column is (a, -s_a d, c_a d)")
def _(ctx):
    al, a, th, d = 1.1, -0.4, 2.0, 0.8
    T = mdh(al, a, th, d)
    ok = np.allclose(T[3], [0, 0, 0, 1]) and np.allclose(
        T[:3, 3], [a, -np.sin(al) * d, np.cos(al) * d], atol=EXACT_ATOL)
    return ok, "position column matches (a_{i-1}, -sin(alpha) d_i, cos(alpha) d_i)"


# --------------------------------------------------------------------------- #
# B. SO(3)
# --------------------------------------------------------------------------- #
@check("B  SO(3)", "R R^T = I and det R = +1 for random 6-joint chains")
def _(ctx):
    worst_o, worst_d = 0.0, 0.0
    for _ in range(ctx.samples):
        rows = [(ctx.angles(1)[0], ctx.lengths(1)[0], ctx.angles(1)[0], ctx.lengths(1)[0])
                for _ in range(6)]
        R = modified_chain(rows)[:3, :3]
        worst_o = max(worst_o, err(R @ R.T, np.eye(3)))
        worst_d = max(worst_d, abs(np.linalg.det(R) - 1.0))
    ok = worst_o <= 1e-12 and worst_d <= 1e-12
    return ok, f"{ctx.samples} chains, max |RR^T-I| = {worst_o:.2e}, max |det-1| = {worst_d:.2e}"


@check("B  SO(3)", "homogeneous inverse [R^T, -R^T p] matches numpy.linalg.inv")
def _(ctx):
    worst = 0.0
    for _ in range(200):
        T = mdh(ctx.angles(1)[0], ctx.lengths(1)[0], ctx.angles(1)[0], ctx.lengths(1)[0])
        Ti = np.eye(4)
        Ti[:3, :3] = T[:3, :3].T
        Ti[:3, 3] = -T[:3, :3].T @ T[:3, 3]
        worst = max(worst, err(Ti, np.linalg.inv(T)))
    return worst <= 1e-12, f"200 sets, max |error| = {worst:.2e}"


# --------------------------------------------------------------------------- #
# C. Sign conventions
# --------------------------------------------------------------------------- #
@check("C  Signs", "+theta about +z is counter-clockwise seen from the tip (x -> y)")
def _(ctx):
    R = rot_z(deg(90))[:3, :3]
    small = rot_z(deg(10))[:3, :3] @ np.array([1.0, 0, 0])
    ok = np.allclose(R @ [1, 0, 0], [0, 1, 0], atol=EXACT_ATOL) and small[1] > 0
    return ok, "Rot(z,+90) x = +y; Rot(z,+10) x has positive y-component"


@check("C  Signs", "alpha = -90 deg about x: y -> -z and z -> +y")
def _(ctx):
    R = rot_x(deg(-90))[:3, :3]
    ok = np.allclose(R @ [0, 1, 0], [0, 0, -1], atol=EXACT_ATOL) and \
         np.allclose(R @ [0, 0, 1], [0, 1, 0], atol=EXACT_ATOL)
    return ok, "Rot(x,-90) y = -z, Rot(x,-90) z = +y"


@check("C  Signs", "alpha = +90 deg about x: y -> +z and z -> -y")
def _(ctx):
    R = rot_x(deg(90))[:3, :3]
    ok = np.allclose(R @ [0, 1, 0], [0, 0, 1], atol=EXACT_ATOL) and \
         np.allclose(R @ [0, 0, 1], [0, -1, 0], atol=EXACT_ATOL)
    return ok, "Rot(x,+90) y = +z, Rot(x,+90) z = -y"


@check("C  Signs", "alpha = 180 deg about x leaves x unchanged and negates y and z")
def _(ctx):
    R = rot_x(deg(180))[:3, :3]
    return close(R, np.diag([1.0, -1.0, -1.0]), EXACT_ATOL)


@check("C  Signs", "reversed axis: Rot(-z,theta) = Rot(z,-theta) (Rodrigues about -z)")
def _(ctx):
    worst = max(err(rodrigues([0, 0, -1], t), rot_z(-t)[:3, :3]) for t in ctx.angles(500))
    return worst <= EXACT_ATOL, f"500 angles, max |error| = {worst:.2e}"


@check("C  Signs", "reversed axis: Rot(-x,alpha) = Rot(x,-alpha) (Rodrigues about -x)")
def _(ctx):
    worst = max(err(rodrigues([-1, 0, 0], t), rot_x(-t)[:3, :3]) for t in ctx.angles(500))
    return worst <= EXACT_ATOL, f"500 angles, max |error| = {worst:.2e}"


@check("C  Signs", "Trans(z,-d) is the inverse of Trans(z,d)")
def _(ctx):
    worst = max(err(trans_z(-d) @ trans_z(d), np.eye(4)) for d in ctx.lengths(500))
    return worst <= EXACT_ATOL, f"500 distances, max |error| = {worst:.2e}"


# --------------------------------------------------------------------------- #
# D. Ordering
# --------------------------------------------------------------------------- #
@check("D  Ordering", "left hand: Rot(x,alpha) and Trans(x,a) commute")
def _(ctx):
    worst = max(err(rot_x(al) @ trans_x(a), trans_x(a) @ rot_x(al))
                for al, a in zip(ctx.angles(500), ctx.lengths(500)))
    return worst <= EXACT_ATOL, f"500 sets, max |error| = {worst:.2e}"


@check("D  Ordering", "right hand: Rot(z,theta) and Trans(z,d) commute")
def _(ctx):
    worst = max(err(rot_z(t) @ trans_z(d), trans_z(d) @ rot_z(t))
                for t, d in zip(ctx.angles(500), ctx.lengths(500)))
    return worst <= EXACT_ATOL, f"500 sets, max |error| = {worst:.2e}"


@check("D  Ordering", "order matters: Modified product != reversed (Standard-order) product")
def _(ctx):
    al, a, th, d = 0.9, 0.5, 0.7, 0.3                  # generic, non-degenerate
    modified = rot_x(al) @ trans_x(a) @ rot_z(th) @ trans_z(d)
    reversed_ = rot_z(th) @ trans_z(d) @ trans_x(a) @ rot_x(al)
    e = err(modified, reversed_)
    return e > 1e-3, f"generic parameters: max |difference| = {e:.3f} (must be clearly non-zero)"


@check("D  Ordering", "order matters: swapping the hands (right before left) changes the result")
def _(ctx):
    al, a, th, d = 0.9, 0.5, 0.7, 0.3
    modified = rot_x(al) @ trans_x(a) @ rot_z(th) @ trans_z(d)
    swapped = rot_z(th) @ trans_z(d) @ rot_x(al) @ trans_x(a)
    e = err(modified, swapped)
    return e > 1e-3, f"generic parameters: max |difference| = {e:.3f} (must be clearly non-zero)"


@check("D  Ordering", "degenerate sanity: with alpha = a = 0 both orders coincide")
def _(ctx):
    th, d = 0.7, 0.3
    return close(rot_z(th) @ trans_z(d), trans_z(d) @ rot_z(th), EXACT_ATOL)


# --------------------------------------------------------------------------- #
# E. Standard <-> Modified
# --------------------------------------------------------------------------- #
def _random_standard_chain(ctx: Ctx, joints: int) -> List[SRow]:
    return [(ctx.angles(1)[0], ctx.lengths(1)[0], ctx.lengths(1)[0], ctx.angles(1)[0])
            for _ in range(joints)]


@check("E  Std <-> Mod", "Standard rows -> Modified rows (+tool row) give the same T (random 4-joint chains)")
def _(ctx):
    worst = 0.0
    for _ in range(ctx.samples):
        s = _random_standard_chain(ctx, 4)
        worst = max(worst, err(standard_chain(s), modified_chain(standard_to_modified(s))))
    return worst <= 1e-12, f"{ctx.samples} chains, max |error| = {worst:.2e}"


@check("E  Std <-> Mod", "Modified rows (+tool row) -> Standard rows give the same T (random 4-joint chains)")
def _(ctx):
    worst = 0.0
    for _ in range(ctx.samples):
        s = _random_standard_chain(ctx, 4)
        m = standard_to_modified(s)                     # a valid Modified table with a tool row
        worst = max(worst, err(modified_chain(m), standard_chain(modified_to_standard(m, True))))
    return worst <= 1e-12, f"{ctx.samples} chains, max |error| = {worst:.2e}"


@check("E  Std <-> Mod", "round trip Standard -> Modified -> Standard is the identity on the table")
def _(ctx):
    worst = 0.0
    for _ in range(200):
        s = _random_standard_chain(ctx, 5)
        back = modified_to_standard(standard_to_modified(s), True)
        worst = max(worst, err(np.array(s), np.array(back)))
    return worst <= EXACT_ATOL, f"200 tables, max |error| = {worst:.2e}"


@check("E  Std <-> Mod", "guard: Modified table with alpha_0 or a_0 != 0 is refused for conversion")
def _(ctx):
    try:
        modified_to_standard([(0.3, 0.0, 0.1, 0.0)], False)
    except ValueError:
        return True, "ValueError raised as intended"
    return False, "no error raised for a non-convertible first row"


# --------------------------------------------------------------------------- #
# F. Worked examples
#    Expected matrices are transcribed from the report at the printed precision.
#    Modified rows are (alpha_{i-1}, a_{i-1}, theta_i, d_i).
# --------------------------------------------------------------------------- #
def M(rows) -> np.ndarray:
    return np.array(rows, dtype=float)


# ---- Example 1: single-joint motions ----
@check("F1 Example 1", "(a) A1 = Rot(z,60 deg) and matches the report matrix")
def _(ctx):
    A = mdh(0, 0, deg(60), 0)
    rep = M([[0.5, -0.866, 0, 0], [0.866, 0.5, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    ok1, d1 = close(A, rot_z(deg(60)), EXACT_ATOL)
    ok2, d2 = close(A, rep, REPORT_ATOL)
    return ok1 and ok2, f"vs Rot(z,60): {d1}; vs report: {d2}"


@check("F1 Example 1", "(b) A1 = Trans(z,1.5) and matches the report matrix")
def _(ctx):
    A = mdh(0, 0, 0, 1.5)
    rep = M([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1.5], [0, 0, 0, 1]])
    ok1, d1 = close(A, trans_z(1.5), EXACT_ATOL)
    ok2, d2 = close(A, rep, REPORT_ATOL)
    return ok1 and ok2, f"vs Trans(z,1.5): {d1}; vs report: {d2}"


@check("F1 Example 1", "(c) A1 = Rot(x,-90)Trans(x,1) = [[1,0,0,1],[0,0,1,0],[0,-1,0,0],[0,0,0,1]]")
def _(ctx):
    A = mdh(deg(-90), 1, 0, 0)
    rep = M([[1, 0, 0, 1], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]])
    return close(A, rep, REPORT_ATOL)


@check("F1 Example 1", "(c) frame {1}: y1 = -z0, z1 = +y0, origin one unit along x0")
def _(ctx):
    A = mdh(deg(-90), 1, 0, 0)
    y1, z1, p = A[:3, 1], A[:3, 2], A[:3, 3]
    ok = np.allclose(y1, [0, 0, -1], atol=EXACT_ATOL) and np.allclose(z1, [0, 1, 0], atol=EXACT_ATOL) \
        and np.allclose(p, [1, 0, 0], atol=EXACT_ATOL)
    return ok, f"y1 = {y1.round(6)}, z1 = {z1.round(6)}, origin = {p.round(6)}"


# ---- Example 2: planar RR arm ----
def ex2_rows(th1: float, th2: float, l1: float = 1.0, l2: float = 0.7) -> List[Row]:
    return [(0, 0, th1, 0), (0, l1, th2, 0), (0, l2, 0, 0)]      # last row = fixed tool row


def ex2_closed(th1, th2, l1=1.0, l2=0.7) -> np.ndarray:
    c12, s12 = np.cos(th1 + th2), np.sin(th1 + th2)
    return np.array([[c12, -s12, 0, l1 * np.cos(th1) + l2 * c12],
                     [s12, c12, 0, l1 * np.sin(th1) + l2 * s12],
                     [0, 0, 1, 0], [0, 0, 0, 1.0]])


@check("F2 Example 2", "individual A1, A2, A3 match the report's numeric matrices")
def _(ctx):
    A = [mdh(*r) for r in ex2_rows(deg(30), deg(45))]
    rep = [M([[0.866, -0.5, 0, 0], [0.5, 0.866, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]),
           M([[0.7071, -0.7071, 0, 1], [0.7071, 0.7071, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]),
           M([[1, 0, 0, 0.7], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])]
    worst = max(err(a, r) for a, r in zip(A, rep))
    return worst <= REPORT_ATOL, f"max |error| = {worst:.2e} (tol {REPORT_ATOL:.0e})"


@check("F2 Example 2", "T03 equals its closed form")
def _(ctx):
    return close(modified_chain(ex2_rows(deg(30), deg(45))), ex2_closed(deg(30), deg(45)), EXACT_ATOL)


@check("F2 Example 2", "T03 matches the report's numeric matrix")
def _(ctx):
    rep = M([[0.2588, -0.9659, 0, 1.0472], [0.9659, 0.2588, 0, 1.1761], [0, 0, 1, 0], [0, 0, 0, 1]])
    return close(modified_chain(ex2_rows(deg(30), deg(45))), rep, REPORT_ATOL)


@check("F2 Example 2", "tip P = (cos30 + 0.7 cos75, sin30 + 0.7 sin75) = (1.0472, 1.17615); orientation 75 deg")
def _(ctx):
    T = modified_chain(ex2_rows(deg(30), deg(45)))
    P_geo = np.array([np.cos(deg(30)) + 0.7 * np.cos(deg(75)), np.sin(deg(30)) + 0.7 * np.sin(deg(75))])
    ok_p, dp = close(T[:2, 3], P_geo, EXACT_ATOL)
    ok_r, dr = close(T[:2, 3], [1.0472, 1.17615], 5e-5)
    phi = np.degrees(np.arctan2(T[1, 0], T[0, 0]))
    ok_o = abs(phi - 75.0) < 1e-9
    return ok_p and ok_r and ok_o, f"vs planar construction: {dp}; vs report: {dr}; orientation = {phi:.6f} deg"


@check("F2 Example 2", "Standard-DH table gives the same T")
def _(ctx):
    m = ex2_rows(deg(30), deg(45))
    return close(modified_chain(m), standard_chain(modified_to_standard(m, True)), 1e-12)


# ---- Example 3: RRR articulated arm ----
D1, A2_, A3_ = 0.5, 0.8, 0.6


def ex3_rows(th1, th2, th3) -> List[Row]:
    return [(0, 0, th1, D1), (deg(90), 0, th2, 0), (0, A2_, th3, 0), (0, A3_, 0, 0)]


def ex3_closed(th1, th2, th3) -> np.ndarray:
    c1, s1 = np.cos(th1), np.sin(th1)
    c2, s2 = np.cos(th2), np.sin(th2)
    c23, s23 = np.cos(th2 + th3), np.sin(th2 + th3)
    r = A2_ * c2 + A3_ * c23
    return np.array([[c1 * c23, -c1 * s23, s1, c1 * r],
                     [s1 * c23, -s1 * s23, -c1, s1 * r],
                     [s23, c23, 0, D1 + A2_ * s2 + A3_ * s23],
                     [0, 0, 0, 1.0]])


EX3 = (deg(30), deg(45), deg(-60))


@check("F3 Example 3", "individual A1..A4 match the report's numeric matrices")
def _(ctx):
    A = [mdh(*r) for r in ex3_rows(*EX3)]
    rep = [M([[0.866, -0.5, 0, 0], [0.5, 0.866, 0, 0], [0, 0, 1, 0.5], [0, 0, 0, 1]]),
           M([[0.7071, -0.7071, 0, 0], [0, 0, -1, 0], [0.7071, 0.7071, 0, 0], [0, 0, 0, 1]]),
           M([[0.5, 0.866, 0, 0.8], [-0.866, 0.5, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]),
           M([[1, 0, 0, 0.6], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])]
    worst = max(err(a, r) for a, r in zip(A, rep))
    return worst <= REPORT_ATOL, f"max |error| = {worst:.2e} (tol {REPORT_ATOL:.0e})"


@check("F3 Example 3", "T04 equals its closed form")
def _(ctx):
    return close(modified_chain(ex3_rows(*EX3)), ex3_closed(*EX3), EXACT_ATOL)


@check("F3 Example 3", "T04 matches the report's numeric matrix")
def _(ctx):
    rep = M([[0.8365, 0.2241, 0.5, 0.9918], [0.483, 0.1294, -0.866, 0.5726],
             [-0.2588, 0.9659, 0, 0.9104], [0, 0, 0, 1]])
    return close(modified_chain(ex3_rows(*EX3)), rep, REPORT_ATOL)


@check("F3 Example 3", "position = independent geometric construction = (0.99181, 0.57262, 0.91039)")
def _(ctx):
    th1, th2, th3 = EX3
    rho = A2_ * np.cos(th2) + A3_ * np.cos(th2 + th3)          # horizontal reach in the arm plane
    z = D1 + A2_ * np.sin(th2) + A3_ * np.sin(th2 + th3)        # height
    P_geo = np.array([rho * np.cos(th1), rho * np.sin(th1), z])  # rotate by theta1 about z0
    P = modified_chain(ex3_rows(*EX3))[:3, 3]
    ok1, d1 = close(P, P_geo, EXACT_ATOL)
    ok2, d2 = close(P, [0.99181, 0.57262, 0.91039], 5e-5)
    return ok1 and ok2, f"rho = {rho:.4f}, z = {z:.4f}; vs construction: {d1}; vs report: {d2}"


@check("F3 Example 3", "z2 = (sin th1, -cos th1, 0): horizontal shoulder axis")
def _(ctx):
    th1 = EX3[0]
    R02 = modified_chain(ex3_rows(*EX3)[:2])[:3, :3]
    return close(R02[:, 2], [np.sin(th1), -np.cos(th1), 0], EXACT_ATOL)


@check("F3 Example 3", "y2 = +z0 at theta2 = 0 (alpha_1 = +90 deg)")
def _(ctx):
    R02 = modified_chain(ex3_rows(EX3[0], 0.0, EX3[2])[:2])[:3, :3]
    return close(R02[:, 1], [0, 0, 1], EXACT_ATOL)


@check("F3 Example 3", "z2 = z3 = z4 (parallel axes 2, 3 and the tool frame)")
def _(ctx):
    rows = ex3_rows(*EX3)
    z = [modified_chain(rows[:k])[:3, 2] for k in (2, 3, 4)]
    e = max(err(z[0], z[1]), err(z[0], z[2]))
    return e <= EXACT_ATOL, f"max |z_j - z_k| = {e:.2e}"


@check("F3 Example 3", "Standard-DH table gives the same T")
def _(ctx):
    m = ex3_rows(*EX3)
    return close(modified_chain(m), standard_chain(modified_to_standard(m, True)), 1e-12)


@check("F3 Example 3", "closed form valid for random configurations")
def _(ctx):
    worst = max(err(modified_chain(ex3_rows(*q)), ex3_closed(*q))
                for q in zip(ctx.angles(ctx.samples), ctx.angles(ctx.samples), ctx.angles(ctx.samples)))
    return worst <= 1e-12, f"{ctx.samples} configurations, max |error| = {worst:.2e}"


# ---- Example 4: SCARA RRPR ----
S_A1, S_A2, S_D1, S_D4 = 0.5, 0.4, 0.4, 0.1


def ex4_rows(th1, th2, d3, th4) -> List[Row]:
    # No tool row in this example: the last Standard row has a_4 = alpha_4 = 0.
    return [(0, 0, th1, S_D1), (0, S_A1, th2, 0), (deg(180), S_A2, 0, d3), (0, 0, th4, S_D4)]


def ex4_closed(th1, th2, d3, th4) -> np.ndarray:
    phi = th1 + th2 - th4
    c1, s1 = np.cos(th1), np.sin(th1)
    c12, s12 = np.cos(th1 + th2), np.sin(th1 + th2)
    return np.array([[np.cos(phi), np.sin(phi), 0, S_A1 * c1 + S_A2 * c12],
                     [np.sin(phi), -np.cos(phi), 0, S_A1 * s1 + S_A2 * s12],
                     [0, 0, -1, S_D1 - d3 - S_D4],
                     [0, 0, 0, 1.0]])


EX4 = (deg(30), deg(45), 0.15, deg(60))


@check("F4 Example 4", "individual A1..A4 match the report's numeric matrices")
def _(ctx):
    A = [mdh(*r) for r in ex4_rows(*EX4)]
    rep = [M([[0.866, -0.5, 0, 0], [0.5, 0.866, 0, 0], [0, 0, 1, 0.4], [0, 0, 0, 1]]),
           M([[0.7071, -0.7071, 0, 0.5], [0.7071, 0.7071, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]),
           M([[1, 0, 0, 0.4], [0, -1, 0, 0], [0, 0, -1, -0.15], [0, 0, 0, 1]]),
           M([[0.5, -0.866, 0, 0], [0.866, 0.5, 0, 0], [0, 0, 1, 0.1], [0, 0, 0, 1]])]
    worst = max(err(a, r) for a, r in zip(A, rep))
    return worst <= REPORT_ATOL, f"max |error| = {worst:.2e} (tol {REPORT_ATOL:.0e})"


@check("F4 Example 4", "T04 equals its closed form (phi = th1 + th2 - th4)")
def _(ctx):
    return close(modified_chain(ex4_rows(*EX4)), ex4_closed(*EX4), EXACT_ATOL)


@check("F4 Example 4", "T04 matches the report's numeric matrix")
def _(ctx):
    rep = M([[0.9659, 0.2588, 0, 0.5365], [0.2588, -0.9659, 0, 0.6364],
             [0, 0, -1, 0.15], [0, 0, 0, 1]])
    return close(modified_chain(ex4_rows(*EX4)), rep, REPORT_ATOL)


@check("F4 Example 4", "tip = planar construction = (0.53654, 0.63637, 0.15); height d1 - d3 - d4 = 0.15")
def _(ctx):
    th1, th2, d3, _th4 = EX4
    P_geo = np.array([S_A1 * np.cos(th1) + S_A2 * np.cos(th1 + th2),
                      S_A1 * np.sin(th1) + S_A2 * np.sin(th1 + th2),
                      S_D1 - d3 - S_D4])
    P = modified_chain(ex4_rows(*EX4))[:3, 3]
    ok1, d1 = close(P, P_geo, EXACT_ATOL)
    ok2, d2 = close(P, [0.53654, 0.63637, 0.15], 5e-5)
    return ok1 and ok2, f"vs construction: {d1}; vs report: {d2}"


@check("F4 Example 4", "z1 = z2 = +z0 and z3 = z4 = -z0 (alpha_2 = 180 deg flips the quill axis)")
def _(ctx):
    rows = ex4_rows(*EX4)
    z = [modified_chain(rows[:k])[:3, 2] for k in (1, 2, 3, 4)]
    up, down = np.array([0, 0, 1.0]), np.array([0, 0, -1.0])
    ok = np.allclose(z[0], up) and np.allclose(z[1], up) and np.allclose(z[2], down) and np.allclose(z[3], down)
    return ok, "z1, z2, z3, z4 = " + ", ".join(str(v.round(6)) for v in z)


@check("F4 Example 4", "y3 = -y2 at theta3 = 0 (end-on flip)")
def _(ctx):
    A3 = mdh(deg(180), S_A2, 0.0, EX4[2])                       # frame {3} expressed in {2}
    return close(A3[:3, 1], [0, -1, 0], EXACT_ATOL)


@check("F4 Example 4", "tool x4 at angle th1 + th2 - th4 = 15 deg in the top view")
def _(ctx):
    x4 = modified_chain(ex4_rows(*EX4))[:3, 0]
    ang = np.degrees(np.arctan2(x4[1], x4[0]))
    return abs(ang - 15.0) < 1e-9, f"angle of x4 in the xy-plane = {ang:.6f} deg"


@check("F4 Example 4", "Standard-DH table gives the same T")
def _(ctx):
    m = ex4_rows(*EX4)
    return close(modified_chain(m), standard_chain(modified_to_standard(m, False)), 1e-12)


@check("F4 Example 4", "closed form valid for random configurations")
def _(ctx):
    n = ctx.samples
    q = zip(ctx.angles(n), ctx.angles(n), ctx.rng.uniform(0, 0.3, n), ctx.angles(n))
    worst = max(err(modified_chain(ex4_rows(*p)), ex4_closed(*p)) for p in q)
    return worst <= 1e-12, f"{n} configurations, max |error| = {worst:.2e}"


# --------------------------------------------------------------------------- #
# Runner
# --------------------------------------------------------------------------- #
def run(seed: int, samples: int) -> List[Result]:
    ctx = Ctx(seed, samples)
    results: List[Result] = []
    for group, name, fn in CHECKS:
        try:
            ok, detail = fn(ctx)
            results.append(Result(group, name, bool(ok), detail))
        except Exception as exc:                            # a crashing check is a failing check
            results.append(Result(group, name, False, f"exception: {exc!r}\n{traceback.format_exc()}"))
    return results


def main(argv: Sequence[str] = None) -> int:
    ap = argparse.ArgumentParser(description="Numerical verification for the MAE Two-Hand Rule (Modified DH).")
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED, help=f"RNG seed (default {DEFAULT_SEED})")
    ap.add_argument("--samples", type=int, default=DEFAULT_SAMPLES,
                    help=f"random configurations per randomized check (default {DEFAULT_SAMPLES})")
    args = ap.parse_args(argv)

    print("MAE Two-Hand Rule -- numerical kinematics verification (Modified / Craig DH)")
    print(f"script : {Path(__file__).resolve()}")
    print(f"numpy  : {np.__version__}   seed: {args.seed}   samples: {args.samples}")
    print("note   : floating-point verification, not a symbolic proof.\n")

    results = run(args.seed, args.samples)
    group_w = max(len(r.group) for r in results)
    for i, r in enumerate(results, 1):
        tag = "PASS" if r.passed else "FAIL"
        print(f"[{tag}] {i:02d} {r.group:<{group_w}} | {r.name}")
        print(f"{'':>{9 + group_w}}-> {r.detail}")

    n_pass = sum(r.passed for r in results)
    print(f"\nSummary: {n_pass}/{len(results)} checks passed.")
    if n_pass != len(results):
        print("FAILED checks:")
        for i, r in enumerate(results, 1):
            if not r.passed:
                print(f"  {i:02d} {r.group} | {r.name}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

FILES['report/README.md'] = r'''# report/

This folder holds the **final audited PDF** of the report.

**Status: TODO – pending release.** No final audited PDF is committed yet.

## How to add it

1. Finish every blocking item in [`../ASSIST.md`](../ASSIST.md) (pre-release checklist).
2. Export the PDF and name it exactly:

   `MAE_Two_Hand_Rule_Report.pdf`

   For a later edition use `MAE_Two_Hand_Rule_Report_2nd_Edition.pdf` and keep the first edition.
3. Re-run `python3 scripts/verify_kinematics.py` and confirm it passes.
4. Record a checksum next to the file:

   ```bash
   shasum -a 256 report/MAE_Two_Hand_Rule_Report.pdf > report/SHA256SUMS.txt
   ```
5. Tag the release, mint the DOI (e.g. Zenodo), then update `CITATION.cff` and `README.md`.

Do not commit draft PDFs under the final name, and do not commit any file whose
third-party content (e.g. illustrations) lacks cleared redistribution rights.
All materials here are covered by [`../LICENSE`](../LICENSE) (All Rights Reserved).
'''

FILES['figures/README.md'] = r'''# figures/

Figure sources and exports for the report. All figures are © 2026 Mohammad AbuElyan /
MAE Academy (All Rights Reserved) **except** third-party material, which must be
listed in the provenance table below before public release.

## Naming

`fig<NN>_<short-slug>.<ext>` with `NN` equal to the figure number in the report, e.g.
`fig01_two-hand-overview.svg`, `fig24_scara-end-on-view.svg`.
Prefer vector (`.svg`/`.pdf`) for diagrams; use PNG at ≥ 300 dpi only for raster/3-D renders.
Keep editable sources (e.g. `.svg`, scripts) next to exports, named `fig<NN>_<slug>.src.<ext>`.

## Visual inspection standard (every figure, at full resolution and at print size)

- [ ] Axis labels, subscripts and superscripts (e.g. `z_{i-1}`, `x_i^{(0)}`, `y_2'`) are legible at print size.
- [ ] No overlapping labels, clipped arrows or stray/leftover text.
- [ ] Colour convention is respected: red = x-axes, blue = z-axes, purple = DH parameters.
- [ ] Every label, value and sign agrees with the caption, the DH table and the matrices.
- [ ] Rotation senses follow the right-hand rule (not the finger curl of the drawn hand).
- [ ] 2-D drawings of 3-D situations say which view they are (e.g. "z toward viewer").
- [ ] Every figure is referenced in the text, and numbering is sequential.

## Provenance table (fill in before release)

| Figure(s) | Source / author | Licence or permission | Cleared for public redistribution? |
|---|---|---|---|
| Hand illustration used in Figures 1–2 | TODO (report states it was "supplied") | TODO | **TODO – blocking** |
| MAE logo / page header | MAE Academy | own | yes (brand use still reserved) |
| All other figures | author (generated) | own | TODO confirm |
'''


# --------------------------------------------------------------------------- #
# Writer
# --------------------------------------------------------------------------- #
def write_text(path: Path, text: str) -> None:
    """UTF-8, LF line endings, on every platform."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def generate(root: Path, force: bool, dry_run: bool) -> int:
    root = root.resolve()
    created: List[str] = []
    overwritten: List[str] = []
    skipped: List[str] = []

    targets: Dict[str, str] = dict(FILES)
    for d in KEEP_DIRS:
        targets[f"{d}/.gitkeep"] = ""

    for rel, text in targets.items():
        path = root / rel
        exists = path.exists()
        if exists and not force:
            skipped.append(rel)
            continue
        if rel.endswith(".py"):                       # never ship a script that does not parse
            ast.parse(text, filename=rel)
        if not dry_run:
            write_text(path, text)
            if rel == "scripts/verify_kinematics.py":
                path.chmod(0o755)
        (overwritten if exists else created).append(rel)

    tag = "[dry-run] " if dry_run else ""
    print(f"{tag}output root: {root}")
    for label, items in (("created", created), ("overwritten", overwritten),
                         ("skipped (exists; use --force)", skipped)):
        for rel in items:
            print(f"{tag}  {label:<30} {rel}")
    print(f"{tag}{len(created)} created, {len(overwritten)} overwritten, {len(skipped)} skipped.")
    print(f"{tag}Pending by design: DOI (CITATION.cff, README.md) and the final audited PDF (report/).")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Generate the MAE Two-Hand Rule repository scaffold.")
    ap.add_argument("--out", type=Path, default=DEFAULT_ROOT,
                    help=f"output root (default: {DEFAULT_ROOT})")
    ap.add_argument("--force", action="store_true", help="overwrite existing files")
    ap.add_argument("--dry-run", action="store_true", help="report actions without writing")
    args = ap.parse_args(argv)
    return generate(args.out, args.force, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
