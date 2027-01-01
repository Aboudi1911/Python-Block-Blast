import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import Highscores
import Mainframe
import Shapes
import WebInput
from Highscores import highscores


class GridTests(unittest.TestCase):
    def setUp(self):
        Mainframe.createGameGrid(8)
        Mainframe.buttons = [[MagicMock() for _ in range(8)] for _ in range(8)]
        Mainframe.pointsLabel = MagicMock()
        Mainframe.points = 0
        Mainframe.currentShape = [(0, 0)]

    def fill(self, cells):
        for x, y in cells:
            Mainframe.gameGrid[x][y] = "X"

    def test_shape_cannot_leave_the_grid_or_overlap(self):
        self.fill([(3, 3)])
        self.assertTrue(Mainframe.placementValidation([(0, 0), (7, 7)]))
        self.assertFalse(Mainframe.placementValidation([(7, 8)]))
        self.assertFalse(Mainframe.placementValidation([(-1, 0)]))
        self.assertFalse(Mainframe.placementValidation([(3, 3)]))

    def test_full_row_and_column_clear_together(self):
        self.fill([(2, y) for y in range(8)] + [(x, 5) for x in range(8)] + [(0, 0)])
        Mainframe.rowScan()
        self.assertEqual(Mainframe.points, 200)
        left = [(x, y) for x in range(8) for y in range(8) if Mainframe.gameGrid[x][y]]
        self.assertEqual(left, [(0, 0)])

    def test_game_is_over_only_when_the_shape_fits_nowhere(self):
        #A checkerboard has no two empty cells side by side
        self.fill([(x, y) for x in range(8) for y in range(8) if (x + y) % 2])
        self.assertFalse(Mainframe.checkGameOver())
        Mainframe.currentShape = [(0, 0), (0, 1)]
        self.assertTrue(Mainframe.checkGameOver())

    def test_every_position_can_be_reached(self):
        for length in range(1, 6):
            Mainframe.currentShape = [(0, y) for y in range(length)]
            self.fill([(x, y) for x in range(8) for y in range(8)])
            for start in (0, 8 - length):
                for y in range(length):
                    Mainframe.gameGrid[7][start + y] = ""
                self.assertFalse(Mainframe.checkGameOver())
                self.fill([(7, start + y) for y in range(length)])


class ShapeTests(unittest.TestCase):
    def test_shapes_have_no_repeated_cells_and_fit_the_preview(self):
        for _ in range(500):
            shape = Shapes.getRandomShape()
            self.assertEqual(len(shape), len(set(shape)))
            for axis in (0, 1):
                values = [cell[axis] for cell in shape]
                self.assertLess(max(values) - min(values), 5)


class HighscoreTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.table = Path(folder.name) / "table.html"
        for target, name, value in (
            (Highscores, "SCORES_FILE", Path(folder.name) / "scores.csv"),
            (WebInput, "TABLE_FILE", self.table),
            (WebInput.webbrowser, "open", MagicMock()),
        ):
            patcher = patch.object(target, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def saved(self):
        return [(s.user, s.score) for s in Highscores.readFile() if s.user is not None]

    def test_only_the_top_ten_are_kept_in_order(self):
        for score in range(12):
            Highscores.highscoresMain(f"P{score}", score * 100)
        self.assertEqual(self.saved(), [(f"P{s}", s * 100) for s in range(11, 1, -1)])

    def test_a_player_keeps_their_best_score(self):
        for score in (300, 100, 500):
            Highscores.highscoresMain("Ada", score)
        self.assertEqual(self.saved(), [("Ada", 500)])

    def test_odd_names_are_stored_and_shown_safely(self):
        Highscores.highscoresMain("a,<b>", 100)
        self.assertEqual(self.saved(), [("a,<b>", 100)])
        self.assertIn("a,&lt;b&gt;", self.table.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
