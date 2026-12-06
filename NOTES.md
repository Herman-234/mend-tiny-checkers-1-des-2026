# Notes — mend-tiny-checkers-1-des-2026

v2: bitboard alpha-beta negamax, iterative deepening 1..11, node cap
12000/iter, transposition table, capture-first ordering, capture
quiescence. Eval man 100 / king 130 + piece-square terms. No clock, no
network, no randomness; only I/O is the env HTTP API. entry.txt written
first to MAKEFUN_OUTPUT_DIR.

Self-test v2: T1 7 ✓, T2 ['c3e5'] ✓, T3 same=True ✓, T4 depth6
score=8 nodes=4817 0.12s ✓. Match vs v1 (8 games): 3W/4D/1L.
T5 note: self-play determinism differs run-to-run (warm vs cold TT);
live and replay both start fresh (TT cold), so replay is identical.
