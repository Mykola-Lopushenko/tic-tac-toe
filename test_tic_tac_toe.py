
import unittest
from tic_tac_toe import HUMAN, AI, empty_cells, winner, game_over, score, minimax

class TestTicTacToe(unittest.TestCase):

    def test_empty_cells(self):
        # Check that empty_cells returns correct indexes of free spots
        board = ["X", "O", "X",
                 " ", " ", " ",
                 "O", "X", " "]
        self.assertEqual(empty_cells(board), [3, 4, 5, 8])

    def test_winner_row(self):
        # Check that winner detects a row win for HUMAN
        board = ["X", "X", "X",
                 "O", " ", "O",
                 " ", " ", " "]
        self.assertEqual(winner(board), HUMAN)

    def test_game_over_draw(self):
        # Check that game_over is True and score is 0 for a draw
        board = ["X","O","X",
                 "X","O","O",
                 "O","X","X"]
        self.assertTrue(game_over(board))
        self.assertEqual(score(board, depth=5), 0)

    def test_minimax_blocks_win(self):
        # Check that AI blocks HUMAN's immediate winning move
        board = ["X","X"," ",
                 "O"," "," ",
                 " "," "," "]
        best_val, move = minimax(board, AI)
        self.assertEqual(move, 2)

if __name__ == "__main__":
    unittest.main()