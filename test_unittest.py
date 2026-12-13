
import unittest
from app import Figure


class TestFigure(unittest.TestCase):

    def test_square(self):
        figure = Figure("квадрат", 10)

        self.assertEqual(figure.get_figure_type(), "квадрат")
        self.assertEqual(figure.get_figure_length(), 10)

    def test_square_angles(self):
        figure = Figure("квадрат", 10)

        self.assertEqual(
            figure.get_angles(),
            [90, 90, 90, 90]
        )

    def test_rectangle_angles(self):
        figure = Figure("прямокутник", 10)

        self.assertEqual(
            figure.get_angles(),
            [90, 90, 90, 90]
        )

    def test_triangle_angles(self):
        figure = Figure("трикутник", 10)

        self.assertEqual(
            figure.get_angles(),
            [60, 60, 60]
        )


if __name__ == "__main__":
    unittest.main()
