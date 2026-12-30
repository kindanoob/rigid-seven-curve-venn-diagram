# A rigid Venn diagram with seven curves and 21 points

[![DOI](https://zenodo.org/badge/github/1517999047.svg)](https://doi.org/10.5281/zenodo.25790667)

A Venn diagram shows every way in which sets can overlap. The usual one with three circles has 8 regions. With seven curves there must be 128 regions, one for every combination of "inside" and "outside".

How few meeting points can such a drawing have? For seven curves the answer is known: 21, and then all seven curves go through every point. But the diagrams of this kind that we know from the literature have a weak spot: some point can be pulled apart into two points, and the drawing is still a Venn diagram. A diagram where this is impossible is called **rigid**. ([PROOF.md](PROOF.md) has the exact definition.)

The [survey of Venn diagrams](https://www.combinatorics.org/files/Surveys/ds5/ds5v3-2005/VennOpenEJC.html) by Frank Ruskey and Mark Weston says (2005, and before that Ruskey's [edition of 2001](https://www.combinatorics.org/files/Surveys/ds5/ds5v2-2001/VennOpenEJC.html)):

> It is not known whether there is a rigid minimum vertex Venn diagram for n = 7.

**There is one.** Here it is:

![Seven coloured curves that all meet in each of 21 points and make 128 regions](venn-7.svg)

In the thin leaves the curves lie close together. Every gap between two lines is a region. The large region in the middle is inside all seven curves.

This repository contains 38 different diagrams of this kind. They are different even if all curves get the same colour. Each has a sevenfold symmetry: it can be drawn so that a turn by 1/7 gives the same picture again, with the curves exchanged.

This also answers, for seven curves, a question in the [draft of Ruskey's book on Venn diagrams](https://github.com/Ruskey-Frank/VD_Book): "What is the least number of intersection points (vertices) in a *rigid* Venn diagram?" For seven curves it is 21.

## Check it yourself

You need Python 3.8 or newer. In this folder, run:

```
python check.py
```

It takes a few seconds and ends with `ALL CHECKS PASSED`. It checks all 38 diagrams. It also checks that the picture itself has 21 meeting points and 128 different regions, and that it shows the first of the 38 diagrams.

One diagram is only 42 whole numbers, so you can also write your own program. [PROOF.md](PROOF.md) explains the numbers and shows why the tests are enough. A second program, `codex_check.py`, was written separately and checks the numbers of the first diagram (it needs Python 3.10).

## How it was found

Look at the drawing from the other side: put a dot in every region and join two dots if an arc separates their regions. This gives a map with 21 faces, each with 14 sides. (This way to look at Venn diagrams is well known.) The sevenfold symmetry leaves three faces to choose. The search tries one simple way in which these three faces can fit together. It takes about half a minute and gives 16,596 hits. Many of them are the same diagram. There are 38 different drawings if all curves have the same colour, and 1,409 different diagrams if we also look at how the curves continue at each point. All of them are rigid. `diagrams.txt` has one example for each of the 38 drawings.

To repeat it, you need a C++20 compiler such as `g++` ([winlibs.com](https://winlibs.com/) for Windows):

```
g++ -std=c++20 -O3 -o search search.cpp
g++ -std=c++20 -O3 -o classes classes.cpp
./search hits.txt
./classes hits.txt
```

On Windows write `.\search` and `.\classes`.

## What was known before

- [Bultena and Ruskey](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r44) (1998) proved the lower bound for the number of points. For seven curves it is 21.
- Ruskey and Weston's survey says that they know 60 symmetric diagrams with seven curves and 21 points, and that "all discovered so far are non-rigid". The book draft (last change April 2025) still says so.
- Stirling Chow and Frank Ruskey found a [polar symmetric diagram](https://www.combinatorics.org/files/Surveys/ds5/ds5v3-2005/VennMin7.html) with 21 points, which is shown in the survey.
- Peter Hamburger and Raymond Pippert found another one: [A symmetrical beauty](https://combinatorialpress.com/ars-articles/volume-066-ars-articles/a-symmetrical-beauty-a-non-simple-7-venn-diagram-with-a-minimum-vertex-set/) (2003). The survey says that it is not rigid either. We rebuilt it, and 14 of its 21 points can be split. (If the figure is meant to turn the other way, there are 7.)
- Hamburger, [Pretty drawings. More doodles and doilies, symmetric Venn diagrams](https://utilitasmathematica.com/index.php/Index/article/view/382) (2005), has symmetric diagrams with seven curves for every possible number of points. The one with 21 points is not rigid: Hamburger himself adds one arc in each of the seven parts and gets a diagram with 28 points. We rebuilt it, and 14 of its 21 points can be split.
- [Mark Weston's master's thesis](https://webhome.cs.uvic.ca/~ruskey/my_students.html) (University of Victoria, 2003) contains many rigid diagrams with seven curves. Its Figure 3.7 is called "a rigid minimum-vertex polar symmetric 7-Venn diagram". But there "minimum" means the minimum for *monotone* diagrams (those that can be drawn with convex curves). This is 35 points, not 21, and the diagram in the figure has 35.

On 28 December 2026 we searched the web, arXiv, Zenodo, GitHub and OpenAlex, and read the parts about seven curves in these sources. (Of "Pretty drawings" we read the longer manuscript from 2002.) On 30 December 2026 we repeated the search of the web, arXiv, Zenodo and GitHub. **We found no earlier example** of a rigid diagram with seven curves and 21 points. If you know one, please open an issue.

The word "rigid" needs some care. The definition in the survey can be read in two ways. Our diagrams are rigid in both. But in the reading that we think is not meant, the diagram of Hamburger and Pippert would be rigid too. [PROOF.md](PROOF.md), Section 1, explains why we think so. `older_examples.py` contains the numbers of the older diagrams that we rebuilt.

## What is open

- How many rigid diagrams with seven curves and 21 points are there? We only searched one family.
- Is there a rigid diagram with eight curves and 37 points? [Chris Dzoba](https://github.com/dzoba/minimum-venn-diagram-8) reported two diagrams with eight curves and 37 points in 2026. We tested both, and neither is rigid, in either reading.

## How AI was used

This repository was developed under my direction with extensive assistance from two AI systems.

- **OpenAI Codex** chose the question, had the idea for the search, wrote `search.cpp` and `codex_check.py`, found the diagrams and drew the picture. It also checked this folder, noticed that the definition can be read in two ways, and counted the 1,409 diagrams.
- **Claude (Anthropic)** checked the result with its own programs, looked for earlier examples, sorted the hits into 38 different drawings, wrote `check.py`, `older_examples.py` and `classes.cpp`, and drafted the proof and the texts.
- **I** asked for a problem that is settled by one object, downloaded the older papers and the thesis that Claude could not open, ran `check.py` on my own computer, had Codex check the finished folder, and decided what to publish.

I read the problem statement and the short proof, and I looked through the code. I did not verify every step of the proof myself. I take full responsibility for this repository.

What is checked by programs: `check.py` tests that each of the 38 lines is a rigid Venn diagram with seven curves and 21 points, that the 38 are different, and that the picture shows the first one. `codex_check.py` tests the first one in a separate way. What is not checked by programs: the short argument in `PROOF.md` that these tests are enough and that fewer than 21 points are impossible, and the search for earlier examples.

**No mathematician has reviewed this work yet.**

## Files

| File | What it is |
|---|---|
| `venn-7.svg` | The picture, the first diagram in `diagrams.txt` |
| `diagrams.txt` | The 38 diagrams, one per line |
| `PROOF.md` | What the numbers mean, and why the tests are enough |
| `check.py` | Checks all diagrams, and that the picture shows the first one |
| `codex_check.py` | A second check of the first diagram |
| `older_examples.py` | Rebuilds two older diagrams and counts the points that can be split |
| `search.cpp` | The search |
| `classes.cpp` | Sorts the hits into different diagrams |
| `LICENSE` | MIT licence: anyone may reuse the files if they keep the notice |

## Credits

**Frank Ruskey** (2001) and **Frank Ruskey and Mark Weston** (2005) asked the question in print. The section "What was known before" says who did the earlier work.

Author: Evgenii Pavlov
