[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/eager-otter-56/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/eager-otter-56/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

# Futoshiki Blitz solver

`main.py` (Python 3, stdlib only) reads the single `.in` file in
`MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the matching `.out` in
`MAKEFUN_OUTPUT_DIR` (fallback `/output`); with no input file it reads stdin
and writes stdout. Run as the harness does: `python3 -P -s main.py`.

Algorithm: bitmask domains per cell; queue-driven propagation (singleton
elimination from row/column peers, inequality bound tightening through empty
cells), hidden-single assignment scanning only dirty row/column units, and
MRV branching (cells ordered by inequality degree for tie-breaking).

Measured locally (Python 3.12, min wall incl. startup, machine under load):
ex1-brief 0.029s, ex2-edges 0.032s, p1-practice (31 puzzles) 0.047s, all
byte-identical to kit references. A self-generated set of 40 minimal-clue
puzzles (24x 8x8, 8x 7x7, 8x 6x6, generator mimicking the kit description)
solved correctly in 0.114s min wall for the whole batch. In-process CPU
A/B on practice+edges+hard40: hidden singles cut search nodes 3554+ -> 699
vs plain queue propagation; dirty-unit scanning and degree-ordered MRV each
gave further single-digit-percent gains; naked pairs and root probing were
tested and rejected (fewer nodes, more time).
