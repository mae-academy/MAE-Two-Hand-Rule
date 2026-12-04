# The MAE Two-Hand Rule — A Kinesthetic Mental Model for Denavit–Hartenberg Parameters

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
