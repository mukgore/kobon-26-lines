# At most 204 triangles for 26 lines or pseudolines: a conditional, computer-assisted check

Paper and code for "Excluding 205 triangles for 26 lines or pseudolines: a conditional, computer-assisted result" ([paper.pdf](paper.pdf)), on the Kobon triangle problem ([OEIS A006066](https://oeis.org/A006066)).

- **Status.** Preprint, not peer reviewed, not formally verified as a whole.
- **Not the first proof.** R. Parpalak obtained the case n = 26 earlier. His draft [STRICT-BOUND-RU.md](https://github.com/parpalak/kobon-even-draft/blob/master/better-bound/STRICT-BOUND-RU.md) (in Russian, published 27 December 2026) proves the more general bound a₃ ≤ ⌊(n(3n − 7) − 2)/9⌋ for all even n ≥ 10 without a computer search. The argument here was found independently and excludes the final cases by SAT solving.
- **The result is conditional.** It relies on statements D1–D7 of the paper, taken from Parpalak's earlier unrefereed draft [MANUSCRIPT-RU.md](https://github.com/parpalak/kobon-even-draft/blob/7bce072/better-bound/MANUSCRIPT-RU.md). His proof uses the same draft, so the two results do not confirm that common part.
- **What the files check.** They check that certain formulas are unsatisfiable. They do not check the imported statements, nor the reduction by hand in the paper.
- **Use of AI.** The argument, programs, computations and texts were produced by Claude (Anthropic), an AI system. The author, Youngjun Cho, chose the direction and has not independently verified the proof.

Corrections are welcome; please open an issue.

## Contents

`paper.pdf`, `paper.tex`, `numbers.tex`: the paper. `CLAUSES.md`: every clause of the formulas with its justification.

`experiments/n26_high/`

| File | Purpose |
|---|---|
| `params.py` | Lists the parameter sets for a component with a vertex of multiplicity at least 4 (Prop. 4 of the paper) |
| `local.py`, `case14.py` | Local SAT model for that component, k=8 and k=14 |
| `indep.py` | Encoding E2 of skeleton (a) |
| `indep_b.py`, `windows.py` | Encoding E2 of skeleton (b), and the 35 placements of the windows with the ends of D left free |
| `certify.py` | Produces an LRAT proof for every formula and checks it with cake_lpr |
| `certified.txt` | Result: case, verdict, solving time, checking time, proof size, SHA-256 of the formula |
| `clause_audit.py` | Attributes every clause to a line of code and checks that `CLAUSES.md` (statement and justification of each line) is complete |
| `ctl_free.py` | Control without fixed signs: relaxing a condition of skeleton (b) gives solutions |
| `plan_check.py` | Independent recount of the 784 end patterns (used by E1 only) |
| `known.py`, `ctl_local.py`, `ctl_rays.py`, `ctl_pairs.py`, `ctl_known.py` | Positive controls. `ctl_rays.py` and `ctl_pairs.py` also show that an earlier clause was wrong (class `Old`) |
| `identity.py` | Numerical test of the imported identities on random line arrangements |
| `proof.py` | CNF writer, and a DRAT check with drat-trim |

`experiments/n26_proof/`

| File | Purpose |
|---|---|
| `enc.py`, `t26e.py`, `run26.py` | Encoding E1 |
| `ends.py`, `plan26.py`, `plan26.json` | The 784 patterns |
| `case_a_results.txt` | Results of E1 for skeleton (b). The letter in the file name does not follow the paper |

`experiments/n28_next/n20_117_found/` holds two of our own arrangements of 20 lines with 117 triangles, as integer lines `a x + b y = c`.

Statement numbers such as "B.4.4" in the comments refer to the draft `better-bound/MANUSCRIPT-RU.md` in https://github.com/parpalak/kobon-even-draft at commit 7bce072. The draft is not included.

## Reproduction

Python 3 with `pip install python-sat==1.9.dev27`. Run from `experiments/n26_high`.

Quick checks, about a minute each or less:

    python3 params.py
    python3 local.py 8
    python3 case14.py
    python3 plan_check.py
    python3 known.py
    python3 ctl_local.py
    python3 identity.py 1 1500
    python3 ctl_rays.py 400
    python3 clause_audit.py --check ../../CLAUSES.md
    python3 ctl_free.py                  (about five minutes)

The full run needs CaDiCaL 3.1.1 (https://github.com/arminbiere/cadical, commit 601d873) and cake_lpr (https://github.com/tanyongkiam/cake_lpr, commit 2f20b14). It writes to `certified.txt` and skips cases already verified there, so move that file away first. Each worker can need about 4 GB of memory; with 3 workers expect less than half an hour. A verdict `KILLED` means that the checker was stopped, usually for lack of memory, and gave no answer; run the command again to repeat those cases.

    python3 certify.py PATH/cadical PATH/cake_lpr 3 10000

Two controls need data from the draft repository (a few minutes each):

    python3 ctl_known.py PATH/kobon-even-draft/counterexamples/28.txt 2
    python3 ctl_pairs.py PATH/kobon-even-draft/exhaustive/14-54/words.txt 40 1

`SHA256SUMS` lists the hashes of all files.

## Licence

Copyright 2026 Youngjun Cho. [CC BY 4.0](LICENSE).
