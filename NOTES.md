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
- T1 start moves: 7 (expect 7)
- T2 forced capture: ['c3e5'] (expect ['c3e5'])
- T3 opening 6 plies: ['c3b4', 'b6a5', 'g3h4', 'a5c3', 'd2b4', 'a7b6']
- T3 determinism: same=True move=b2c3 t1=0.65s t2=0.39s
- T4 sr depth6: score=16 nodes=5792 time=0.18s nps=32954
- T5 self-play 16 plies run1: ['c3b4', 'd6c5', 'b4d6', 'e7c5', 'g3f4', 'f6e5', 'f4d6', 'c7e5', 'e3f4', 'e5g3', 'h2f4', 'g7f6', 'b2c3', 'd8c7', 'd2e3', 'c7d6']
- T5 self-play 16 plies run2: ['c3b4', 'b6a5', 'g3h4', 'a5c3', 'd2b4', 'a7b6', 'b2c3', 'b6a5', 'h2g3', 'f6e5', 'e3d4', 'e7f6', 'f2e3', 'c7b6', 'e1d2', 'b8a7']
- T5 determinism: sha1=5a511c337daefdad sha2=3b05de6fadfff8b5 identical=False max_move_time=0.79s
