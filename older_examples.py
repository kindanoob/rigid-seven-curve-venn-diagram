"""Rebuilds two older diagrams with seven curves and 21 points, and counts the points
that can be split. Each diagram is given like a line of diagrams.txt.

Run:  python older_examples.py
"""
from check import can_be_split, check

# Hamburger and Pippert, A symmetrical beauty (2003), Table 1 and Figure 1. Curve i of the paper is
# digit i - 1 here. The figure shows one seventh of the map. The arc that leaves it at region 12 of
# the table goes to the next copy. The paper numbers the curves clockwise, which gives the first
# version. The second one turns the other way, in case the figure is meant like that.
CLOCKWISE = """
 37  36  44  60  62  58  26  90  91  89  73  65  97 101
  2  10  74  90  26  58  62  60  44  36  37   5   1   0
127  95  94  90  74  75  67   3  19  51  55  53  61  63"""
OTHER_WAY = """
 37  36  44  60  62  58  26  90  91  89  73  65  97 101
 64  66  82  90  26  58  62  60  44  36  37   5   1   0
127  95  94  90  82 114 112  96 100 108 109  45  47 111"""

# Hamburger, Pretty drawings (manuscript of 2002), Table 2 and Figures 16 and 17.
PRETTY = """
  1   5  37  45  44  46 110 126 122  58  26  27  25   9
  1   3   7  15  31  63 127 126 110  46  44  45  37   5
  0   1   9  25  27  26  58 122 126  62  30  14   6   2"""

for name, text in (("Hamburger and Pippert, clockwise", CLOCKWISE),
                   ("Hamburger and Pippert, the other way", OTHER_WAY),
                   ("Hamburger, Pretty drawings", PRETTY)):
    points, _ = check([int(t) for t in text.split()], rigid=False)
    print(name + ": a Venn diagram with 21 points,",
          sum(can_be_split(p) for p in points), "of them can be split")
