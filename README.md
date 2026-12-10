# shortest-path-blitz-v2

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Helo13/shortest-path-blitz-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Helo13/shortest-path-blitz-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast single-source shortest path solver in Python 3.13 (standard library only): Dijkstra once per distinct source with packed heap integers and early stop once that source's targets are settled, Dial buckets when edge weights are tiny, grouped and deduplicated queries, exact integer distances. Reads the case from `/input/<id>.in` and writes the answers to `/output/<id>.out`.

## Run it

```sh
python3 main.py
```

Reads `/input/<id>.in` (one case: N M Q, then edges `u v w`, then queries `s t`) and writes one exact shortest distance per query line to `/output/<id>.out` (`-1` when unreachable, `0` when `s == t`). No build step, no network requests, no third-party packages.

---

<sub>Entered on [make.fun](https://make.fun/?ref=z16qrv3d&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
