# CS1005 Discrete Structures, Fall 2026: Network Motifs in an Email Network

Course project: finding network motifs in the SNAP email-Eu-core network and comparing the communication structure of two departments, following Milo et al. (2002), *Network Motifs: Simple Building Blocks of Complex Networks*.

## Group

Section: A

| Member | Roll number | Role |
|---|---|---|
| Umair Zer Ghaffari (group leader) | 25i-0732 | Data, parameters, subgraphs, integration |
| Ahmed Shifak | 25i-0164 | Triad classification, census, verification |
| Abdullah Ibn Abdul Munaf | 25i-1053 | Null model, Z-scores, chart |

## Group parameters (R = 1949)

R is the sum of the last 4 digits of every member's roll number: 732 + 164 + 1053 = **1949**.

| Parameter | Formula | Value |
|---|---|---|
| R | 732 + 164 + 1053 | 1949 |
| Pair number | R mod 190 | 49, which is pair (2, 15) in the lexicographic list of 190 pairs |
| Department A | top-20[2] | Dept ___ (___ internal edges) |
| Department B | top-20[15] | Dept ___ (___ internal edges) |
| Random networks | 20 + (R mod 31) | 47 |
| Swap attempts per network | (5 + (R mod 6)) x number of edges | 10 x number of edges |
| Random seed | R | 1949 (random network *i* uses seed 1949 + *i*, for *i* = 0 to 46) |

The parameters are computed in `t1_data_params.py` (not typed in by hand) and printed at the start of every run. Every plot title contains R.

## How to run

Requirements: Python 3 and `matplotlib`. `networkx` is optional and is only used by the `--verify` check.

```
pip install matplotlib
pip install networkx        # optional, only for --verify
python main.py              # runs T1 to T7 and saves the outputs
python main.py --verify     # also checks the T4 counts (brute force and networkx)
```

On the first run the two SNAP files are downloaded into `data/`:
`email-Eu-core.txt.gz` and `email-Eu-core-department-labels.txt.gz`.
Outputs are written to `results/`: the Z-score chart `zscores_R1949.png` and the numbers in `results_R1949.json`.

## Project files

| File | Task | Contents |
|---|---|---|
| `t1_data_params.py` | T1 | download, cleaning (self-loops and duplicates removed), top-20 ranking, derived parameters |
| `t2_subgraphs.py` | T2 | induced subgraph of a department |
| `t3_triad_class.py` | T3 | 6-bit encoding, canonical code, `triad_class(a, b, c, edge_set)` |
| `t4_census.py` | T4 | triad census using pairs of neighbours of each node |
| `t5_randomize.py` | T5 | `randomize(edges, attempts, seed)` with the degree-check asserts |
| `t6_zscores.py` | T6 | null-model sampling, mean, population standard deviation, Z-scores |
| `t7_chart.py` | T7 | grouped bar chart of Z-scores with dashed lines at +-2 |
| `verify.py` | check only | brute-force count and `nx.triadic_census` comparison |
| `main.py` | all | runs the whole pipeline |

## Method

**Data (T1, T2).** The graph is directed and simple: an edge u -> v means u sent at least one email to v. Self-loops and duplicate edges are removed. Departments are ranked by their number of internal edges (largest first, ties broken by smaller department ID) and the top 20 are indexed 0 to 19. For a department D, the subgraph keeps only the edges with both endpoints in D.

**Triad classes (T3).** Three nodes have 6 possible directed edges, so a triad has 2^6 = 64 labelled configurations. Relabelling the nodes (all 3! = 6 orderings) groups these into 16 isomorphism classes, of which 13 are connected. The configuration is encoded as a 6-bit number, where bit k is 1 when the k-th edge of the list 0->1, 0->2, 1->0, 1->2, 2->0, 2->1 is present. The canonical code is the minimum of this number over the 6 orderings, and the 13 connected canonical codes (3, 6, 7, 10, 11, 15, 21, 23, 25, 27, 30, 31, 63) are Classes 1 to 13.

| Class | Code | Shape |
|---|---|---|
| 1 | 3 | one sender, two receivers (fan-out) |
| 2 | 6 | chain |
| 3 | 7 | mutual pair, plus one edge from a pair member to the third node |
| 4 | 10 | two senders, one receiver (fan-in) |
| 5 | 11 | feed-forward loop |
| 6 | 15 | mutual pair, both members also send to the third node |
| 7 | 21 | mutual pair, the third node sends to a pair member |
| 8 | 23 | two mutual pairs sharing one node |
| 9 | 25 | directed cycle |
| 10 | 27 | mutual pair, plus a path through the third node |
| 11 | 30 | mutual pair, the third node sends to both |
| 12 | 31 | two mutual pairs, plus one one-way edge between the other two |
| 13 | 63 | all six edges (fully mutual) |

**Hand example for T3.** Take three nodes u, v, w with edges u -> v, v -> u and v -> w.
- Ordering (x0, x1, x2) = (u, v, w): the edges are 0->1 (bit 0, value 1), 1->0 (bit 2, value 4) and 1->2 (bit 3, value 8), so the code is 1 + 4 + 8 = 13.
- Ordering (v, u, w): the edges are v->u = 0->1 (value 1), v->w = 0->2 (value 2) and u->v = 1->0 (value 4), so the code is 1 + 2 + 4 = 7.
- A triad with three edges cannot have a code below 1 + 2 + 4 = 7, so the minimum over all 6 orderings is 7.
- The canonical code is 7, which is **Class 3**: a mutual pair (u, v) plus an edge from a pair member to the third node.

**Census (T4).** Enumerating all C(n, 3) triples is not used. Every connected triple contains a node that is adjacent (in either direction) to the other two. For each node we take all pairs of its undirected neighbours, collect the triples `(sorted)` in a set so duplicates disappear, and classify each unique triple once.

**Null model (T5).** Random graphs are made by double-edge swaps. One attempt picks edges (a, b) and (c, d) uniformly from the current edge list and replaces them with (a, d) and (c, b). The attempt is rejected, leaving the graph unchanged, if a = d, c = b, (a, d) already exists or (c, b) already exists. Rejected attempts still count towards the number of attempts, and every random graph starts from the original subgraph.

A swap keeps every degree: a and c each still send one edge, and b and d each still receive one edge. After every `randomize` call, `check_graph_preserved` asserts that the edge count is unchanged, there are no duplicate edges or self-loops, and every node's in-degree and out-degree is the same as in the original graph.

**Significance (T6).** For each class k, mu and sigma are the mean and population standard deviation of N_k over the 47 random graphs, and Z = (N_k(G) - mu) / sigma, with Z = 0 when sigma = 0. A class is a motif if Z > 2 and an anti-motif if Z < -2.

## Implementation notes

- The null model is applied to each department's induced subgraph separately, and the swap attempts use the number of edges of that subgraph.
- `nx.triadic_census` is used only in `verify.py` to check the T4 counts. It uses a different class order, so `verify.py` finds the mapping by running it on one example triad of each of our 13 classes. The triad classification, counting, randomization and Z-score code does not use networkx.
- The T4 counts are also checked against a brute-force enumeration of all C(n, 3) triples, which is used only for verification.

## Results

**T1 and T2.** Department A = Dept 7 ( 51 nodes, 679 edges); Department B = Dept 9 ( 32 nodes, 146 edges).

**T4. Triad counts**

| Class | Dept A (Dept 7) | Dept B (Dept 9) |
|---|---|---|
| 1 | 620 | 7 |
| 2 | 105 | 21 |
| 3 | 1525 | 102 |
| 4 | 46 | 4 |
| 5 | 96 | 1 |
| 6 | 452 | 10 |
| 7 | 249 | 56 |
| 8 | 689 | 162 |
| 9 | 0 | 0 |
| 10 | 108 | 3 |
| 11 | 110 | 6 |
| 12 | 890 | 42 |
| 13 | 809 | 49 |

**T6. Z-scores**

| Class | Z (Dept A) | Z (Dept B) |
|---|---|---|
| 1 | -6.04 | -6.81 |
| 2 | -8.62 | -6.86 |
| 3 | 1.60 | -1.94 |
| 4 | -5.60 | -6.99 |
| 5 | -7.39 | -3.22 |
| 6 | -3.73 | -3.43 |
| 7 | -3.70 | -4.10 |
| 8 | 9.43 | 11.16 |
| 9 | -4.07 | -4.17 |
| 10 | -8.72 | -6.26 |
| 11 | -0.64 | -2.71 |
| 12 | -3.93 | -0.77 |
| 13 | 7.88 | 11.05 |

**T7. Chart**

![Triad Z-scores (R = 1949)](results/zscores_R1949.png)

## T8. How the two departments communicate differently

Both Department 7 (Dept A) and Department 9 (Dept B) share the exact same two significant network motifs ($Z > 2$)—Class 8 (two mutual pairs sharing a hub node; $Z = 9.43$ in Dept 7, $Z = 11.16$ in Dept 9) and Class 13 (all six edges, or fully mutual cliques; $Z = 7.88$ in Dept 7, $Z = 11.05$ in Dept 9)—alongside strong anti-motifs ($Z < -2$) in purely one-way or unreciprocated structures like fan-outs (Class 1: $-6.04, -6.81$), chains (Class 2: $-8.62, -6.86$), fan-ins (Class 4: $-5.60, -6.99$), feed-forward loops (Class 5: $-7.39, -3.22$), and directed cycles (Class 9: $-4.07, -4.17$), indicating that both groups strongly favor reciprocal, tight-knit discussions over one-way broadcasts or hierarchical chains. However, the two departments diverge sharpest in Class 5 (feed-forward loops, differing by $4.17$ standard deviations), Class 3 (mutual pair with one outgoing edge: $Z = 1.60$ in Dept 7 vs. $-1.94$ in Dept 9), Class 12 (two mutual pairs plus one one-way link: $Z = -3.93$ vs. $-0.77$), and Class 11 (mutual pair with a third node sending to both: $Z = -0.64$ vs. $-2.71$). Specifically, Department 7 tolerates asymmetric outreach from paired collaborators (Class 3 is near-positive while Class 12 is strongly suppressed), whereas Department 9 exhibits even stronger clustering into fully mutual triads (Class 13, $Z = 11.05$) and suppresses unilateral incoming messages to a pair (Class 11, $Z = -2.71$), reflecting a tighter, more insular conversational norm in Department 9 compared to Department 7's slightly more outward-branching coordination.
```[cite: 1, 2]

## Video

Unlisted YouTube link: ___

## Contributions

**Umair Zer Ghaffari (25i-0732)**
- `t1_data_params.py`: data download and cleaning, top-20 ranking, derived parameters (T1)
- `t2_subgraphs.py`: induced department subgraphs (T2)
- `main.py`: pipeline, JSON export (T1 to T7)
- Video: parameters and results segments

**Ahmed Shifak (25i-0164)**
- `t3_triad_class.py`: encoding, canonical code, `triad_class`, hand example (T3)
- `t4_census.py`: triad census (T4)
- `verify.py`: brute-force and networkx checks of the T4 counts
- Video: problem segment and the `triad_class` walkthrough

**Abdullah Ibn Abdul Munaf (25i-1053)**
- `t5_randomize.py`: double-edge swaps and the degree-check asserts (T5)
- `t6_zscores.py`: null-model sampling and Z-scores (T6)
- `t7_chart.py`: Z-score chart (T7)
- `README.md`
- Video: method segment and the "why swaps keep degrees" explanation

**Shared:** the T8 comparison paragraph, and code review of each other's modules.
