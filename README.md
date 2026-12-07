# Tiny Checkers v2

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/littlepxyek-crypto/tiny-checkers-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/littlepxyek-crypto/tiny-checkers-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts (checkers) engine in a single Python file of at most
4,096 bytes, built for the make.fun bounty "The strongest checkers engine
in 4 KB of Python". It plays the house ladder through the contest env:
iterative-deepening alpha-beta search under a fixed node budget (never a
clock, so replays match), a transposition table, capture-only quiescence
(captures are compulsory, so a leaf is never a position with a capture
pending), and an evaluation of material, advancement, centre control and
back-rank guards, with the 40-ply no-capture draw modelled inside the
search.
