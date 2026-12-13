
import pytest


class Figure:

    FIGURES = ["квадрат", "прямокутник", "трикутник"]

    def __init__(self, figure_type, length):
        if figure_type not in self.FIGURES:
            raise ValueError("Невідомий тип фігури")

        if length <= 0:
            raise ValueError("Довжина має бути більшою за нуль")

        self.type = figure_type
        self.length = length

    def get_figure_length(self):
        return self.length



@pytest.fixture
def square():
    return Figure("квадрат", 10)



def test_square_type(square):
    assert square.type == "квадрат"



def test_square_length(square):
    assert square.get_figure_length() == 10



def test_invalid_length():
    with pytest.raises(ValueError):
        Figure("квадрат", 0)



def test_invalid_type():
    with pytest.raises(ValueError):
        Figure("коло", 10)
