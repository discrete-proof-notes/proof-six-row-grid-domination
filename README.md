# Every six-row rectangular grid is 1,2-efficient

[Original question / 原题](https://doi.org/10.61091/um124-11)

In the terminology of Hedetniemi et al.'s grid problem, a selection is 1,2-efficient if every unselected vertex has exactly one selected neighbor and every selected vertex has at most one selected neighbor; adjacency is by a common side. The six-by-n grid admits such a selection for every n≥1. In particular both residue classes in Problem 5.10 always admit one. The original paper already constructs the other residue classes modulo 7 and all even-by-odd grids. [Original paper, §5.6](https://doi.org/10.61091/um124-11)

Encode a column by the six-bit integer whose bit j is one when row j is selected (rows 0 to 5). In the table concatenate the prefix, any nonnegative number of copies of the middle block, and the suffix. The four families give all lengths in the indicated progressions.

| Lengths | Prefix | Repeatable block | Suffix |
|---|---|---|---|
| 3+4k | 25,0 | 38,0,25,0 | 38 |
| 5+4k | 9,32,38,0 | 25,0,38,0 | 25 |
| 8+4k | 25,1,36,36,1,25,0 | 38,0,25,0 | 38 |
| 10+4k | 25,1,36,36,1,25,0 | 38,0,25,0 | 38,32,9 |

The four other lengths 1, 2, 4 and 6 have the respective column lists (18), (4,49), (12,33,33,12) and (12,33,33,12,0,51).

For a triple of columns p,q,r the number of selected neighbors of row j in column q is bit(p,j)+bit(r,j)+bit(q,j−1)+bit(q,j+1), with out-of-range bits and external columns taken as zero. Applying this test to each listed word with zero and one repetition verifies every triple: each repeatable block ends with the last two columns of the prefix, so appending it returns to the same two-column state. All further repetitions consequently introduce only triples already tested. The supplied checker implements this finite certificate. AI-assisted construction for independent review.


## Reproduce

- `python batch4-six-grid-check.py`
