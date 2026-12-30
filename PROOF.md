# Why the diagram is what we say it is

## 1. The words

**Venn diagram.** Seven simple closed curves in the plane that meet in finitely many points. For each of the 128 ways to choose "inside" or "outside" for every curve, the points of the plane with this choice form exactly one region: it is not empty and it is in one piece. Curves may cross or touch, and more than two curves may go through a point.

**Separable point, rigid diagram.** Go once around a meeting point and write down the curve of every arc that ends there. With seven curves through the point, this circular list has 14 entries, and every curve is there twice. Cut the list into two parts A and B of neighbouring entries. If exactly one curve C occurs in both parts, and each part has more than two entries, the point is *separable*: it can be pulled apart into two points joined by an arc of C, and the result is again a Venn diagram. A diagram without separable points is *rigid*.

**What does "more than two" count?** The survey of Ruskey and Weston writes "|A| > 2 and |B| > 2". We count entries, so blue, black, blue has three. Weston's thesis has the same definition, and its example (page 7) uses exactly such a part with three entries and two curves. The survey calls the diagram of Hamburger and Pippert non-rigid, and this is true only if entries are counted. If someone prefers to count different curves, fewer points are separable, and more diagrams are rigid. **Our 38 diagrams are rigid in both senses**, because test 5 below doesn't look at the size of the parts. But if different curves are counted, the diagram of Hamburger and Pippert from 2003 is rigid too, and ours would not be the first.

**Label.** Number the curves 0 to 6. The label of a region is the sum of 2^k over all curves k that it is inside of. So the labels are 0 to 127, and two regions on both sides of an arc of curve k differ exactly in the digit k of the binary label.

## 2. Fewer than 21 points are impossible

This is a known bound (Bultena and Ruskey, 1998). We repeat the proof.

Take the V meeting points and the E arcs between them as a drawing in the plane. The drawing is in one piece: otherwise there would be two curves that don't meet, and then one of the four combinations inside/outside for these two curves would be missing. There are 128 regions, so Euler's formula gives

V − E + 128 = 2, which means E − V = 126.

Every curve goes at most once through a point, so at most 14 arcs end at a point, and E ≤ 7V. So 126 = E − V ≤ 6V, and V ≥ 21. With V = 21, all seven curves go through every point.

## 3. How 42 numbers describe a diagram

The first line of `diagrams.txt`, in three rows:

```
1   3   7  23  22  30  62 126 122 106 104 105  41  33
1   0  64  72  76 108 110 126  62  30  22  23   7   3
33 41 105 104 106 122 126 127 125  93  89  25  17   1
```

Each row lists the labels of the 14 regions around one meeting point, in cyclic order. The other 18 points come from the sevenfold symmetry: replace curve k by curve k + 1 (and 6 by 0) in all labels, up to six times. This gives 21 points.

## 4. What the program tests, and why it is enough

Call two neighbours (x, y) in such a cyclic list a *step*. `check.py` tests:

1. Around each point there are 14 different regions. Neighbours differ in exactly one curve, and every curve occurs exactly twice.
2. No step occurs twice, and with (x, y) also (y, x) occurs.
3. Going around the regions gives exactly 128 regions, one for every label from 0 to 127. Everything is connected, and points − arcs + regions = 21 − 147 + 128 = 2.
4. For every curve k, the arcs between regions that differ in k form one closed line through all 21 points.
5. Around each point, no two regions that are not neighbours differ in exactly one curve.

**It is a Venn diagram.** Take 21 discs, one for each meeting point, and write its 14 labels as corners around the edge. By 2, every side of a disc fits to exactly one side of another disc, in the opposite direction. Glue them together there. Around a corner the discs form a ring. Test 3 counts these rings: there are 128, one for each label, so two rings never share a label. This gives a closed surface on which left and right are defined everywhere. By 3 it is connected and has Euler number 128 − 147 + 21 = 2, so it is a sphere. Now draw the diagram on it: the meeting points are the centres of the discs, and an arc goes from centre to centre across every glued side. Around each of the 128 corners lies one region.

By 1 and 4, every curve is one closed line that goes through each point once, so it doesn't cross itself. By the Jordan curve theorem it cuts the sphere into two sides. If we walk on one side of curve k from region to region and avoid the meeting points, we never cross curve k, so digit k of the label stays the same. Crossing curve k changes it. So digit k tells exactly on which side of curve k a region lies. By 3, every label belongs to exactly one region. If we choose the region with label 0 as the outer one, the sphere becomes the plane, and digit 1 means "inside".

**It is rigid.** Suppose a point is separable, with parts A and B and common curve C. Every curve has two arcs at the point. A curve other than C has both arcs in the same part, and C has one arc in each part. Now walk around the point over the arcs of A, from the region before A to the region after A. We cross C once and every other curve of A twice. So these two regions differ exactly in C. Both parts have at least three entries, so the two regions are not neighbours. Test 5 excludes this. ∎

(If a part has only one entry, C, nothing is really split: the cut only makes a bend in C. The two regions are then neighbours, and the test skips them.)

**The points are the fewest possible.** There are 21, see Section 2.

## 5. How many different ones

There are two ways to count. In both we ignore the choice of the outer region, and mirror images.

**All curves have the same colour.** Then only the points and arcs of the drawing count. The 38 lines of `diagrams.txt` are 38 different drawings in this sense. To test this, the program starts at one step, walks through the whole map, gives the regions numbers in the order in which it meets them, and writes down the neighbours of every region in cyclic order. This text determines the map. The program does this from every possible starting step, in both directions, and takes the smallest text as a fingerprint. So two maps have the same fingerprint exactly if they are the same.

**We can tell the curves apart.** At a meeting point, 14 arcs come together, and the same drawing can allow different ways to continue the seven curves there. The names of the curves don't matter. If we count this too, the 16,596 hits of the search are 1,409 different diagrams. `classes.cpp` counts both ways. All 16,596 hits pass the five tests.

The search went through one family of drawings only. So there are at least 1,409 rigid diagrams with 21 points. We don't know the exact number.
