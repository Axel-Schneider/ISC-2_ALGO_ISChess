import unittest

from Bots.LC_libs import keys


class KeysTests(unittest.TestCase):
    def test_player_colors(self):
        self.assertEqual(keys.WHITE, "w")
        self.assertEqual(keys.BLACK, "b")

    def test_piece_types(self):
        self.assertEqual(
            {
                keys.PAWN,
                keys.KNIGHT,
                keys.BISHOP,
                keys.ROOK,
                keys.QUEEN,
                keys.KING,
            },
            {"p", "n", "b", "r", "q", "k"},
        )


if __name__ == "__main__":
    unittest.main()
