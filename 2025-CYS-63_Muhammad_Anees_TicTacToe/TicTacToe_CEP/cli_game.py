"""
Command-line version of Tic-Tac-Toe. Run with:  python cli_game.py
"""
from tictactoe_logic import (new_board, make_move, ai_move, winner,
                             is_draw, HUMAN, AI, EMPTY)


def show_board(board):
    """Print the board. Empty cells show their number (1-9) to help the player."""
    print()
    for row in range(3):
        cells = []
        for col in range(3):
            i = row * 3 + col
            cells.append(board[i] if board[i] != EMPTY else str(i + 1))
        print("  " + " | ".join(cells))
        if row < 2:
            print("  ---------")
    print()


def human_move(board):
    """Keep asking until the human gives a valid, empty cell. Returns the index."""
    while True:
        text = input("Your move (1-9): ").strip()
        if not text.isdigit() or not (1 <= int(text) <= 9):
            print("Please type a number from 1 to 9.")
            continue
        index = int(text) - 1          # player types 1-9, code uses 0-8
        if board[index] != EMPTY:
            print("That cell is already taken. Choose an empty cell.")
            continue
        return index


def announce_result(board):
    w = winner(board)
    if w == HUMAN:
        print("You win! Congratulations.")
    elif w == AI:
        print("The AI wins. Better luck next time.")
    else:
        print("It's a draw.")


def main():
    print("=== Tic-Tac-Toe vs AI ===")
    print("You are X and go first. The AI is O.")
    board = new_board()
    show_board(board)

    while True:
        # Human turn
        board = make_move(board, human_move(board), HUMAN)
        show_board(board)
        if winner(board) or is_draw(board):
            break

        # AI turn
        print("AI is thinking...")
        board = make_move(board, ai_move(board), AI)
        show_board(board)
        if winner(board) or is_draw(board):
            break

    announce_result(board)


if __name__ == "__main__":
    main()
