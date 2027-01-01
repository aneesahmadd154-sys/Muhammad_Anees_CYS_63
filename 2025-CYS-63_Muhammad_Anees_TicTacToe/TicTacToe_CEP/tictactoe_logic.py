"""
Core logic for Tic-Tac-Toe (no GUI or input code here).

Board representation: a list of 9 strings, each 'X', 'O' or ' ' (empty).
Cell numbering (index):

     0 | 1 | 2
    -----------
     3 | 4 | 5
    -----------
     6 | 7 | 8

The human is 'X' and always moves first. The AI is 'O'.
"""

HUMAN = 'X'
AI = 'O'
EMPTY = ' '

# Every set of 3 indexes that forms a winning line:
# 3 rows, 3 columns, 2 diagonals.
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def new_board():
    """Return an empty board."""
    return [EMPTY] * 9


def legal_moves(board):
    """Return the list of indexes of empty cells (the legal moves)."""
    return [i for i in range(9) if board[i] == EMPTY]


def make_move(board, index, player):
    """
    Return a NEW board with `player`'s mark placed at `index`.
    The original board is not changed.
    Raises ValueError if the move is illegal (cell occupied or out of range).
    """
    if index not in range(9):
        raise ValueError("Cell number must be between 0 and 8")
    if board[index] != EMPTY:
        raise ValueError("Cell is already occupied")
    new_state = board[:]          # copy the list
    new_state[index] = player
    return new_state


def winner(board):
    """Return 'X' or 'O' if someone has three in a line, otherwise None."""
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board):
    """A draw means the board is full and nobody has won."""
    return winner(board) is None and len(legal_moves(board)) == 0


def is_game_over(board):
    """The game ends on a win or a draw."""
    return winner(board) is not None or is_draw(board)


def _score_if_terminal(board, depth):
    """
    Score of a finished game, from the AI's point of view, or None if the
    game is not finished yet.
        AI wins    -> 10 - depth   (quicker win = bigger score)
        HUMAN wins -> depth - 10   (slower loss = bigger score)
        draw       -> 0
    """
    w = winner(board)
    if w == AI:
        return 10 - depth
    if w == HUMAN:
        return depth - 10
    if is_draw(board):
        return 0
    return None


# ---------------------------------------------------------------------------
# Plain Minimax (no pruning). Kept for comparison and for the report.
# ---------------------------------------------------------------------------
def minimax_plain(board, player, depth=0):
    """Returns (score, best_move). Explores every branch."""
    terminal = _score_if_terminal(board, depth)
    if terminal is not None:
        return terminal, None

    best_move = None
    if player == AI:
        best_score = -100                       # AI maximizes
        for move in legal_moves(board):
            score, _ = minimax_plain(make_move(board, move, AI), HUMAN, depth + 1)
            if score > best_score:
                best_score, best_move = score, move
    else:
        best_score = 100                        # Human minimizes
        for move in legal_moves(board):
            score, _ = minimax_plain(make_move(board, move, HUMAN), AI, depth + 1)
            if score < best_score:
                best_score, best_move = score, move
    return best_score, best_move


# ---------------------------------------------------------------------------
# Minimax with Alpha-Beta pruning (the version the AI uses).
# ---------------------------------------------------------------------------
def minimax(board, player, depth=0, alpha=-100, beta=100):
    """
    Minimax with Alpha-Beta pruning.

    alpha : best score the AI (maximizer) is already guaranteed so far
    beta  : best score the human (minimizer) is already guaranteed so far

    If alpha >= beta, the remaining moves in this branch cannot change the
    final decision, so we stop looking at them ("prune" the branch).

    Returns (score, best_move). The result is the same as minimax_plain.
    """
    terminal = _score_if_terminal(board, depth)
    if terminal is not None:
        return terminal, None

    best_move = None
    if player == AI:
        best_score = -100
        for move in legal_moves(board):
            score, _ = minimax(make_move(board, move, AI), HUMAN, depth + 1, alpha, beta)
            if score > best_score:
                best_score, best_move = score, move
            alpha = max(alpha, best_score)
            if alpha >= beta:                   # human would never allow this branch
                break
    else:
        best_score = 100
        for move in legal_moves(board):
            score, _ = minimax(make_move(board, move, HUMAN), AI, depth + 1, alpha, beta)
            if score < best_score:
                best_score, best_move = score, move
            beta = min(beta, best_score)
            if beta <= alpha:                   # AI already has something better
                break
    return best_score, best_move


def ai_move(board):
    """Return the index of the best move for the AI on this board."""
    _, move = minimax(board, AI)
    return move
