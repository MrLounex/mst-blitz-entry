# mst-blitz-entry

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/MrLounex/mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/MrLounex/mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Rebuilt entry for the Minimum Spanning Tree Blitz bounty, rewritten
after the first submission failed the transcript authorship checks.
The program reads the graph from `/input` (`graph.txt`, or the kit's
single `<id>.in`: first line `n m`, then `m` lines `u v w`, vertices
`0..n-1`) and writes the exact MST total weight as one line to
`/output/answer.txt` plus `/output/<stem>.out`; disconnected graphs
answer `-1` and a lone vertex answers `0`. Kruskal with union-by-size
and path halving, self-loops dropped while reading, edges packed into
single integers when vertex ids fit in 18 bits so sorting stays fast,
and an early exit once n-1 edges join the tree. Re-verified against
all 7 kit examples after the rewrite. Python 3.13, standard library
only, no dependencies to install.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=lounex-v&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
