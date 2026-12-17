import unittest

from Bots.LC_libs import StringMethodes as sm


class StringMethodesTests(unittest.TestCase):
    def test_occupancy(self):
        self.assertFalse(sm.is_occupated(""))
        self.assertTrue(sm.is_occupated("pw"))
        self.assertTrue(sm.is_occupated("kb"))

    def test_team_and_color_predicates(self):
        self.assertTrue(sm.is_teammate("pw", "w"))
        self.assertFalse(sm.is_teammate("pb", "w"))
        self.assertTrue(sm.is_white("pw"))
        self.assertFalse(sm.is_white("pb"))
        self.assertTrue(sm.is_black("pb"))
        self.assertFalse(sm.is_black("pw"))

    def test_piece_type_predicates(self):
        predicates = (
            (sm.is_pawn, "pw"),
            (sm.is_knight, "nb"),
            (sm.is_bishop, "bw"),
            (sm.is_rook, "rb"),
            (sm.is_queen, "qw"),
            (sm.is_king, "kw"),
        )

        for predicate, piece in predicates:
            with self.subTest(predicate=predicate.__name__, piece=piece):
                self.assertTrue(predicate(piece))
                self.assertFalse(predicate("x" + piece[1]))


if __name__ == "__main__":
    unittest.main()
