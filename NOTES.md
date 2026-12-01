# Notes — mend-tiny-checkers-1-des-2026

Engine: bitboard alpha-beta negamax, iterative deepening (depth 1..9) with a
fixed node cap per iteration (2500 nodes after depth 1), so every move is
deterministic and replay-identical. Transposition table, capture-first move
ordering with killer/history-style scoring, capture quiescence past depth 0.
Eval mirrors the house style: man 100 / king 130, piece-square terms for
advancement, centre and back-rank safety, king centrality, plus a trade term
that rewards the side ahead as pieces come off. No clock, no network, no
unseeded randomness; the only I/O is the env HTTP API.

## Self-test results
- T1 start moves: 7 (expect 7)
- T2 forced capture: ['c3e5'] (expect ['c3e5'])
- T3 opening 6 plies: ['g3f4', 'd6c5', 'h2g3', 'c7d6', 'c3d4', 'f6e5']
- T3 determinism: same=True move=d4f6 t1=0.00s t2=0.00s
- T4 sr depth6: score=3 nodes=1467 time=0.03s nps=43860
- T5 self-play 16 plies run1: ['g3f4', 'd6c5', 'h2g3', 'c7d6', 'c3d4', 'f6e5', 'd4f6', 'g7e5', 'b2c3', 'e7f6', 'c3b4', 'b6a5', 'd2c3', 'a7b6', 'e3d4', 'c5e3']
- T5 self-play 16 plies run2: ['g3f4', 'd6c5', 'h2g3', 'c7d6', 'c3d4', 'f6e5', 'd4f6', 'g7e5', 'b2c3', 'e7f6', 'c3b4', 'b6a5', 'd2c3', 'a7b6', 'e3d4', 'c5e3']
- T5 determinism: sha1=1d59577502ef442f sha2=1d59577502ef442f identical=True max_move_time=0.26s
