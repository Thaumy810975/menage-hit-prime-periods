# Exact prime periods of low-order ménage hit coefficients

## Problem Statement

For $n\ge2$, let $H_r(n)$ count permutations $\pi$ of the residues modulo $n$ with exactly $r$ rows $i$ satisfying $\pi(i)=i$ or $\pi(i)=i+1\bmod n$. At $n=1$ use the polynomial convention in [A058087](https://oeis.org/A058087). Mark van Hoeij's OEIS questions concern divisibility of $H_r(n)+2H_r(n+p)+H_r(n+2p)$ by primes $p$, for the two-hit and three-hit diagonals. Both congruences have public Lean proofs. [A000033](https://oeis.org/A000033) · [A000159](https://oeis.org/A000159) · [Two-hit proof](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/6243) · [Three-hit proof](https://github.com/lefttosolve2/open-math-agents/pull/41936)

## Main Result

For every odd prime $p$ and every $0\le r<p$, the signed coefficients $(-1)^nH_r(n)\bmod p$ are affine on each progression of step $p$. Their least period is $p^2$, and the unsigned least period is $2p^2$. For the three-hit diagonal at $p=3$, the proposed divisibility holds exactly when $3\mid n$.

## How to Verify

Run `python3 verify.py` with Python 3.10 or later. The verifier prints three `PASS` lines covering the published values, exact re-enumeration for $2\le n\le8$, and arithmetic period and congruence checks. The [English PDF](proof.pdf), [LaTeX source](proof.tex) and [Chinese proof](中文证明.md) contain the argument for all parameter values in the theorem. Run `tectonic proof.tex` to rebuild the PDF.

## Proof Overview

After reversing the sum in the hit formula, each term contains a factorial. Only the first $p$ terms survive modulo $p$. Their denominators contain at most one factor of $p$ when $r<p$, so a shift by $p$ turns the nonintegral polynomial terms into ordinary derivatives modulo $p$. On a particular residue class a single derivative survives, giving a nonzero slope and hence exact periods.

## AI Assistance Disclosure

Zhang Weizhi (Capital Medical University) directed the project. OpenAI Codex developed the proof, wrote and ran the verification code, and drafted the notes. The verification uses direct permutation counts and exact integer arithmetic. Independent human review has not been recorded.

The code is under the [MIT license](LICENSE). The notes and PDF are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
