# Every clause and its justification

One row for each line of code that adds clauses. `clause_audit.py --check CLAUSES.md` builds one formula of every type, attributes every clause to
the line that adds it, and checks that exactly these lines are listed here. Columns "used in": k8, k14 = vertex of multiplicity four; A = skeleton (a), encoding E2;
b = skeleton (b), encoding E2; a, B = skeletons (a), (b), encoding E1 (cross-check only, not part of the proof).

"Def" means that the clauses only define an auxiliary variable, in the direction or directions stated. They exclude no arrangement.
"Section" and "D" refer to the paper; A.x and B.x to the draft at commit 7bce072. The result stays conditional on D1-D7.

## Signs and faces (`local.py`), used by the proof

| Line | Used in | What the clauses say | Justification |
|---|---|---|---|
| `local.py:15` | k8 k14 A b | Each triple has exactly one of the signs +, -, 0 | Section 5, definition of the sign |
| `local.py:28` | k8 k14 A b | Four lines: at most one sign change; one zero: this holds for both replacements; two or three zeros are impossible, four are allowed | Section 5. Two concurrent triples of four lines share two lines, so all four are concurrent. A single triple point can be opened either way |
| `local.py:29` | k8 k14 A b | F(q) holds exactly if the four lines q are concurrent | Def (both directions) |
| `local.py:36` | k8 k14 A b | E(a,x,y) implies that a∩x and a∩y are different points | Def (one direction) |
| `local.py:39` | k8 k14 A b | E(a,x,y) implies that no crossing lies strictly between a∩x and a∩y on a | Def (one direction) |
| `local.py:41` | k8 k14 A b | A triangular face has its three crossings pairwise neighbouring | Section 5. Nothing forces a possible face to be marked, so this is not restrictive |
| `local.py:51` | k8 k14 A b | w holds exactly if the marked face {a,b,y} lies in the given sector at a∩b; then the sector is of type T | Def (both directions) |
| `local.py:52` | k8 k14 A b | A T-sector contains a marked face | Def (other direction) |

## Vertex of multiplicity four (`local.py`, `case14.py`), used by the proof

| Line | Used in | What the clauses say | Justification |
|---|---|---|---|
| `local.py:30` | k8 k14 | Some four lines are concurrent | Section 4: D has a high vertex and its lines are in L |
| `local.py:32` | k8 k14 | Only one set of four lines is concurrent | Prop. 4: exactly one high vertex, of multiplicity four |
| `local.py:66` | k8 k14 | All eight sectors at that vertex are T | Lemma 3 |
| `local.py:71` | k8 k14 | No two neighbouring N-sectors at a triple vertex | Prop. 4: u=Z=0; all triple vertices seen here are in D (Section 4, first bullet of the local problem) |
| `local.py:72` | k8 k14 | No isolated T-sector at a triple vertex | Prop. 4: I=0 |
| `local.py:77` | k8 k14 | A simple vertex with a double half-edge has at most one N-sector, unless it is the first vertex of line 0 or k-1 | Such a vertex is in D. Two N-sectors next to each other would give a ray or an unused segment; u=0, and the only rays are the two at TTNN vertices (Prop. 4, a=2) |
| `local.py:83` | k8 k14 | first(a,x) holds exactly if a∩x is the first vertex of a and simple | Def (both directions) |
| `local.py:87` | k8 k14 A b | The two lines of a short corner meet first (or last) on each other, at a simple vertex | k8, k14: Section 4, short corners (1,2),(3,4),.. and (n,n+1),(n+2,n+3),..; A: D2, D7 and Section 3; b: D7, corners of the three pairs only |
| `local.py:95` | k8 k14 | The first vertex of line 0 and of line k-1 is simple | Prop. 4: both ends of D are at TTNN vertices |
| `local.py:96` | k8 k14 | There the half-edge opposite to the ray is double | The word TTNN: the ray lies between the two N-sectors, the opposite half-edge between the two T-sectors |
| `case14.py:12` | k14 | n holds exactly if the sector at a vertex of multiplicity exactly three is N | Def (both directions) |
| `case14.py:15` | k14 | No simple vertex TTTT | Prop. 4: z=0 in the third parameter set; a TTTT vertex has double half-edges and so is in D |
| `case14.py:17` | k14 | W holds exactly if the simple vertex is TTTN with the N at the given place | Def (both directions) |
| `case14.py:21` | k14 | At most ten N-sectors at triple vertices, at least eight vertices TTTN | Prop. 4: s/2=10 and (p-2)/2=8. Exact numbers are known; the clauses use one inequality each |

## Skeleton (a), encoding E2 (`indep.py`), used by the proof

| Line | Used in | What the clauses say | Justification |
|---|---|---|---|
| `indep.py:10` | A | No four concurrent lines | Section 3 (a): D has no high vertex, and pairs have none (D6) |
| `indep.py:21` | A | The rays of the pairs and of D start at simple vertices | D6 for pairs (S1, S2); Section 3 (a): D is a path with two TNNN vertices. This is where a ray at a triple vertex is excluded, and here the exclusion is proved |
| `indep.py:30` | A | Auxiliary: at a triple vertex the half-edge of a borders a T-sector formed with the third line | Def (one direction) |
| `indep.py:32` | A | Every half-edge is a ray from a simple vertex, or borders a T-sector, or belongs to a line on which the crossings with 0 and 1 are neighbours | u=1, and the unused segment joins lines 0 and 1. Weaker than needed: on such a line both sides are exempt |
| `indep.py:37` | A | At a triple vertex exactly one of three consecutive sectors is N | D6: word TTNTTN; all triple vertices belong to pairs |
| `indep.py:38` | A | Opposite sectors at a triple vertex have the same type | D6: word TTNTTN |
| `indep.py:39` | A | At most eight triple points | Four pairs with two each. Follows from `indep.py:47`-`indep.py:60` |
| `indep.py:47` | A | The four inner lines of a window take the four roles C1, C2, d1, d2, one each; exactly one line outside the window is B | D6: the seven lines of L_C are distinct and only B is outside R_C; D7: R_C is the window |
| `indep.py:53` | A | The first vertex on the line of the ray is its simple crossing with d (vertex S1 or S2) | D6 |
| `indep.py:55` | A | S1 and T1 (S2 and T2) are neighbours on that line | D6: double segment |
| `indep.py:56` | A | T1 and S (T2 and S) are neighbours on that line | D6: double segment |
| `indep.py:58` | A | The axis, an inner line q and an outer line x are concurrent exactly if q has the role C and x is B | D6: T1, T2 are the only triple vertices |
| `indep.py:60` | A | No other triple point | Section 3 (a) |
| `indep.py:68` | A | end(a,x) implies that a∩x is the extreme vertex of a and simple | Def (one direction) |

## Skeleton (b), encoding E2 (`indep_b.py`, `windows.py`), used by the proof

| Line | Used in | What the clauses say | Justification |
|---|---|---|---|
| `indep_b.py:13` | b | No four concurrent lines | Case assumption of skeleton (b): D has no high vertex; pairs have none (D6) |
| `indep_b.py:22` | b | Roles C1, C2, d1, d2 and B, as in `indep.py:47` | D6, D7 |
| `indep_b.py:28` | b | S1 (S2) is the first vertex of the ray's line and simple; T1 and S (T2 and S) are neighbours | D6 |
| `indep_b.py:30` | b | S1 and T1 (S2 and T2) are neighbours | D6 |
| `indep_b.py:32` | b | The axis, an inner line q and an outer line x are concurrent exactly if q has the role C and x is B | D6. Such a point has two lines of the window, so it cannot belong to D (`indep_b.py:38`) |
| `indep_b.py:36` | b | At T1, T2 exactly one of three consecutive sectors is N | D6: word TTNTTN |
| `indep_b.py:37` | b | At T1, T2 opposite sectors have the same type | D6: word TTNTTN |
| `indep_b.py:38` | b | Any other triple point has at least two of the eight lines of R_D | Section 3 (b): it is in D, and |L_D\R_D| = ε ≤ 1 |
| `indep_b.py:42` | b | U(a,x,y) can only mark a pair of neighbouring crossings, and only with two of the eight lines | Def (one direction); two lines because ε ≤ 1 |
| `indep_b.py:43` | b | At most two marks U | Section 3 (b): u ≤ 2; if a segment ends at a triple vertex it needs two marks, but then Z ≥ 1 and u = 1 |
| `indep_b.py:52` | b | Auxiliary, as `indep.py:30` | Def (one direction) |
| `indep_b.py:54` | b | Auxiliary: the segment towards the given side is marked U | Def (one direction) |
| `indep_b.py:55` | b | Every half-edge is a ray, or borders a T-sector, or lies on a marked segment | Definition of an unused segment |
| `indep_b.py:63` | b | tip(a,x) implies that no crossing of a lies strictly beyond a∩x; the vertex may be simple or triple | Def (one direction). An earlier version used the strict end(a,x) here, which had no justification for rays of D |
| `indep_b.py:72` | b | end(a,x) implies that a∩x is the extreme vertex of a and simple | Def (one direction); used only for S1, S2 in `indep_b.py:28` |

## Encoding E1 (`enc.py`), cross-check only

| Line | Used in | What the clauses say | Justification |
|---|---|---|---|
| `enc.py:19` | a B | One of the signs +, -, 0; the sign 0 exists only for triples that may be concurrent (T1, T2 of a pair; in B also triples with two lines of R_D) | Section 5; Section 3 |
| `enc.py:25` | a B | Four lines: no pattern + - + or - + -, where 0 counts as either sign | Section 5 |
| `enc.py:27` | a B | No two zeros among four lines | No high vertex |
| `enc.py:35` | a B | Neighbouring crossings are different | Def |
| `enc.py:40` | a B | Neighbouring crossings have nothing strictly between them | Def |
| `enc.py:41` | a B | Two different crossings with nothing between them are neighbours | Def (other direction) |
| `enc.py:45` | a B | Three lines form a face exactly if their crossings are pairwise neighbours | Def (both directions) |
| `enc.py:50` | B | At most one line G outside R_D passes through vertices of D | ε ≤ 1 (Section 3 (b)). |
| `enc.py:53` | B | The line outside R_D at a triple vertex of D is G | as above |
| `enc.py:57` | B | If a double segment leads from a triple vertex of D to a line outside R_D, that line is G | The far end of the double segment is in D. |
| `enc.py:77` | a B | Auxiliary: a face formed with another line through the same triple point | Def (one direction) |
| `enc.py:78` | a B | Auxiliary, first end | Def (one direction) |
| `enc.py:79` | a B | Auxiliary, second end | Def (one direction) |
| `enc.py:83` | B | An unused segment that involves a line outside R_D involves G | Its ends are vertices of D |
| `enc.py:84` | a B | Every bounded segment is a side of a face, except between lines 0 and 1 (a) or if marked unused (B). Rays are not mentioned, so they may start at triple points | Section 3 |
| `enc.py:91` | a B | Order of the crossings of the six lines of a pair | B.4.4 |
| `enc.py:97` | a B | T1 and T2 lie on the same line outside the window | D6 (line B) |
| `enc.py:98` | a B | There is exactly one such line | D6 |
| `enc.py:100` | a B | The six faces S1T1Y1, S2T2Y2, Y1XZ1, Y2XZ2, ST1V1, ST2V2 | B.4.5. |
| `enc.py:104` | a B | The three faces on B: ST1T2, S1T1Y1', S2T2Y2' | B.4.2.1 |
| `enc.py:109` | a B | First and last vertex on each of the six lines; short corners of the end pattern | B.4.2 (iv), B.4.3; end pattern |
| `enc.py:113` | B | Counter for at most two unused segments | u ≤ 2, as `indep_b.py:43` |
| `enc.py:115` | B | Counter | as above |
| `enc.py:116` | B | Counter | as above |
| `enc.py:117` | B | Counter | as above |
