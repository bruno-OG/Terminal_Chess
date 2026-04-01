"""Test script to verify all game cards run correctly."""
from chess import Chess
import pandas as pd

test_files = ['3_move_cm_gc.txt', 'Castling_gc.txt', 'EnPassant_gc.txt', 'Stalemate_gc.txt']

for gc_file in test_files:
    print('='*50)
    print(f'Testing: {gc_file}')
    print('='*50)
    game = Chess()
    game.game_card_flag = True
    game.gc = pd.read_csv(gc_file, header=None, delimiter=' ')
    game.flag_p = 'p'

    for t in range(len(game.gc)):
        P = 'P1' if t % 2 == 0 else 'P2'
        p = 'w' if t % 2 == 0 else 'b'
        if game.gc[1][t] == 'end':
            print(f'  Turn {t}: {P} typed end')
            break
        src = game.gc[1][t]
        dst = game.gc[2][t]
        c1, i1 = src[0], src[1]
        c2, i2 = dst[0], dst[1]
        result = game.move(c1, i1, c2, i2, p)
        print(f'  Turn {t}: {P} {src}->{dst} = {result}')
        if not result:
            print(f'  *** MOVE FAILED ***')
            break
        game.turn = t
        if game.check_mate():
            print('  >>> GAME ENDED by checkmate/stalemate')
            break
    print()
    print(game.board)
    print()

print('All tests complete!')
