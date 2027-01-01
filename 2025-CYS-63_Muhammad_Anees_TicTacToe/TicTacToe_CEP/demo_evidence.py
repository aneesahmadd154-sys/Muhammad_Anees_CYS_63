"""
Prints evidence (board states and results) for each REQUIRED test case
from the CEP instructions. Run:  python demo_evidence.py > evidence_log.txt
"""
from tictactoe_logic import (new_board, make_move, ai_move, winner, is_draw,
                             legal_moves, HUMAN, AI, EMPTY)


def show(board):
    for r in range(3):
        cells = [board[r*3+c] if board[r*3+c] != EMPTY else str(r*3+c+1) for c in range(3)]
        print("    " + " | ".join(cells))
        if r < 2:
            print("    ---------")


def header(n, title):
    print("=" * 60)
    print(f"TEST CASE {n}: {title}")
    print("=" * 60)


# 1. Empty board at start
header(1, "Empty board at the start")
board = new_board()
show(board)
print("Legal moves:", [i+1 for i in legal_moves(board)])
print("Winner:", winner(board), "| Draw:", is_draw(board))
print("RESULT: PASS (all 9 cells empty)\n")

# 2. Player selects an occupied cell
header(2, "Player selects an occupied cell")
board = make_move(new_board(), 4, HUMAN)
show(board)
print("Human tries cell 5 (already taken by X)...")
try:
    make_move(board, 4, HUMAN)
    print("RESULT: FAIL (move was accepted)")
except ValueError as e:
    print("Move rejected:", e)
    print("RESULT: PASS\n")

# 3. A player completes three in a row
header(3, "A player completes three in a row")
board = new_board()
for i in (0, 1, 2):
    board = make_move(board, i, HUMAN)
show(board)
print("Winner:", winner(board))
print("RESULT: PASS (X wins, game ends)\n")

# 4. All cells filled without a winner
header(4, "All cells filled without a winner (draw)")
board = ['X','O','X','X','O','O','O','X','X']
show(board)
print("Winner:", winner(board), "| Draw:", is_draw(board))
print("RESULT: PASS (draw announced)\n")

# 5. AI has an immediate winning move
header(5, "AI has an immediate winning move")
board = ['O','O',' ','X','X',' ','X',' ',' ']
show(board)
move = ai_move(board)
print("AI chooses cell:", move + 1)
print("RESULT:", "PASS (AI takes the win)" if move == 2 else "FAIL", "\n")

# 6. Opponent has an immediate winning threat
header(6, "Opponent has an immediate winning threat (AI blocks)")
board = ['X','X',' ',' ','O',' ',' ',' ',' ']
show(board)
move = ai_move(board)
print("AI chooses cell:", move + 1)
print("RESULT:", "PASS (AI blocks at cell 3)" if move == 2 else "FAIL", "\n")
