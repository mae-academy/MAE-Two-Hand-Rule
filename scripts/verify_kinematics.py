#!/usr/bin/env python3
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
