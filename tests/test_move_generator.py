import unittest
from unittest.mock import patch

from Bots.LC_libs.MoveGenerator import MoveGenerator
from Bots.LC_libs.LC_search import search


class MoveGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.generator = MoveGenerator()
        self.board = [["" for _ in range(8)] for _ in range(8)]

    def place(self, row, col, piece):
        self.board[col][row] = piece

    def moves(self, row, col, player="w"):
        moves = self.generator.get_moves(player, self.board, row, col)
        self.assertIsInstance(moves, list)
        return set(moves)

    def test_get_moves_dispatches_by_piece_type(self):
        pieces_and_methods = (
            ("p", "pawn_moves"),
            ("n", "knight_moves"),
            ("b", "bishop_moves"),
            ("r", "rook_moves"),
            ("q", "queen_moves"),
            ("k", "king_moves"),
        )

        for piece_type, method_name in pieces_and_methods:
            with self.subTest(piece_type=piece_type):
                self.place(2, 5, piece_type + "w")
                with patch.object(MoveGenerator, method_name, return_value=[]) as move_method:
                    generator = MoveGenerator()
                    self.assertEqual(generator.get_moves("w", self.board, 2, 5), [])
                    move_method.assert_called_once_with("w", self.board, 2, 5)
                self.board[5][2] = ""

    def test_white_pawn_moves_one_square_from_start(self):
        self.place(4, 1, "pw")
        self.assertEqual(self.moves(4, 1), {(2, 4)})

    def test_pawn_cannot_move_forward_into_occupied_square(self):
        self.place(4, 2, "pw")
        self.place(4, 3, "rb")
        self.assertEqual(self.moves(4, 2), set())

    def test_pawn_captures_enemies_but_not_teammates(self):
        self.place(4, 3, "pw")
        self.place(3, 4, "rb")
        self.place(5, 4, "rw")
        self.assertEqual(self.moves(4, 3), {(4, 3), (4, 4)})

    def test_black_pawn_moves_toward_lower_rows(self):
        self.place(4, 6, "pb")
        self.assertEqual(self.moves(4, 6, player="b"), {(5, 4)})

    def test_search_moves_pawns_toward_increasing_rows_for_both_players(self):
        for sequence in ("0w0", "1b2"):
            with self.subTest(sequence=sequence):
                self.setUp()
                self.place(4, 1, "p" + sequence[1])
                self.assertEqual(search(self.board, sequence, 1), ((1, 4), (2, 4)))

    def test_knight_moves_to_unoccupied_and_enemy_squares(self):
        self.place(3, 3, "nw")
        self.place(5, 4, "rb")
        self.place(1, 2, "rw")
        self.assertEqual(
            self.moves(3, 3),
            {
                (1, 2),
                (1, 4),
                (2, 1),
                (2, 5),
                (4, 1),
                (4, 5),
                (5, 2),
                (5, 4),
            }
            - {(2, 1)},
        )

    def test_knight_does_not_wrap_at_board_edges(self):
        self.place(0, 0, "nw")
        self.assertEqual(self.moves(0, 0), {(1, 2), (2, 1)})

    def test_bishop_moves_along_diagonals_until_blocked(self):
        self.place(3, 3, "bw")
        self.place(5, 5, "rb")
        self.place(1, 1, "rw")
        self.assertEqual(
            self.moves(3, 3),
            {
                (2, 2),
                (1, 1),
                (0, 0),
                (2, 4),
                (1, 5),
                (0, 6),
                (4, 2),
                (5, 1),
                (6, 0),
                (4, 4),
                (5, 5),
            }
            - {(0, 0), (1, 1)},
        )

    def test_rook_moves_along_ranks_and_files_until_blocked(self):
        self.place(3, 3, "rw")
        self.place(3, 5, "rb")
        self.place(1, 3, "nb")
        self.place(3, 1, "nw")
        expected = {
            (row, 3) for row in range(8) if row != 3
        } | {
            (3, col) for col in range(8) if col != 3
        }
        expected -= {(0, 3), (1, 3), (3, 0), (6, 3), (7, 3)}
        self.assertEqual(self.moves(3, 3), expected)

    def test_queen_combines_bishop_and_rook_moves(self):
        self.place(3, 3, "qw")
        self.assertEqual(len(self.moves(3, 3)), 27)

    def test_king_moves_one_square_and_captures_enemy(self):
        self.place(3, 3, "kw")
        self.place(2, 2, "rb")
        self.place(2, 3, "rw")
        self.assertEqual(
            self.moves(3, 3),
            {
                (2, 2),
                (2, 4),
                (2, 3),
                (3, 4),
                (4, 2),
                (4, 3),
                (4, 4),
            },
        )

    def test_king_moves_stay_inside_board_at_corner(self):
        self.place(0, 0, "kw")
        self.assertEqual(self.moves(0, 0), {(0, 1), (1, 0), (1, 1)})


if __name__ == "__main__":
    unittest.main()
