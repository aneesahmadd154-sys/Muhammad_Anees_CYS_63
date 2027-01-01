"""
Test cases for the Tic-Tac-Toe AI.
Run with:  python -m unittest -v test_tictactoe
The names match the required test cases in the CEP instructions.
"""
import unittest
from tictactoe_logic import (new_board, make_move, legal_moves, winner,
                             is_draw, is_game_over, ai_move,
                             minimax, minimax_plain,
                             HUMAN, AI, EMPTY)


class TestTicTacToe(unittest.TestCase):

    def test_1_empty_board_at_start(self):
        board = new_board()
        self.assertEqual(board, [EMPTY] * 9)
        self.assertEqual(len(legal_moves(board)), 9)
        self.assertIsNone(winner(board))
        self.assertFalse(is_game_over(board))

    def test_2_player_selects_occupied_cell_is_rejected(self):
        board = make_move(new_board(), 4, HUMAN)
        with self.assertRaises(ValueError):
            make_move(board, 4, AI)
        self.assertNotIn(4, legal_moves(board))

    def test_3_three_in_a_row_wins_and_ends_game(self):
        board = new_board()
        for i in (0, 1, 2):                 # X fills the top row
            board = make_move(board, i, HUMAN)
        self.assertEqual(winner(board), HUMAN)
        self.assertTrue(is_game_over(board))

    def test_3b_diagonal_win_detected(self):
        board = ['O', 'X', ' ',
                 ' ', 'O', 'X',
                 ' ', ' ', 'O']
        self.assertEqual(winner(board), AI)

    def test_4_full_board_without_winner_is_draw(self):
        board = ['X', 'O', 'X',
                 'X', 'O', 'O',
                 'O', 'X', 'X']
        self.assertIsNone(winner(board))
        self.assertTrue(is_draw(board))
        self.assertTrue(is_game_over(board))

    def test_5_ai_takes_immediate_winning_move(self):
        # O (AI) has two in the top row and cell 2 is empty
        board = ['O', 'O', ' ',
                 'X', 'X', ' ',
                 'X', ' ', ' ']
        self.assertEqual(ai_move(board), 2)

    def test_6_ai_blocks_opponent_winning_threat(self):
        # X has two in the top row; AI has no win of its own, so it must block cell 2
        board = ['X', 'X', ' ',
                 ' ', 'O', ' ',
                 ' ', ' ', ' ']
        self.assertEqual(ai_move(board), 2)

    def test_7_ai_never_loses_against_every_human_sequence(self):
        """Exhaustively play every possible human strategy against the AI."""
        def play(board, human_turn):
            if winner(board) == HUMAN:
                self.fail("AI lost a game")
            if is_game_over(board):
                return
            if human_turn:
                for move in legal_moves(board):
                    play(make_move(board, move, HUMAN), False)
            else:
                play(make_move(board, ai_move(board), AI), True)

        play(new_board(), True)

    def test_8_alpha_beta_gives_same_score_as_plain_minimax(self):
        """Alpha-Beta must never change the answer, only the speed."""
        checked = 0
        def compare(board, player):
            nonlocal checked
            if is_game_over(board):
                return
            s1, _ = minimax(board, player)
            s2, _ = minimax_plain(board, player)
            self.assertEqual(s1, s2)
            checked += 1
            for move in legal_moves(board):
                nxt = HUMAN if player == AI else AI
                compare(make_move(board, move, player), nxt)

        compare(new_board(), HUMAN)
        compare(make_move(new_board(), 0, HUMAN), AI)   # AI-to-move positions too
        self.assertGreater(checked, 0)


if __name__ == "__main__":
    unittest.main()
