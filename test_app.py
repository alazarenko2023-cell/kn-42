
import pytest
from app import Figure



def test_square_type():
    figure = Figure("квадрат", 10)
    assert figure.get_figure_type() == "квадрат"



def test_square_length():
    figure = Figure("квадрат", 10)
    assert figure.get_figure_length() == 10



def test_square_angles():
    figure = Figure("квадрат", 10)
    assert figure.get_angles() == [90, 90, 90, 90]



def test_rectangle_angles():
    figure = Figure("прямокутник", 10)
    assert figure.get_angles() == [90, 90, 90, 90]



def test_triangle_angles():
    figure = Figure("трикутник", 10)
    assert figure.get_angles() == [60, 60, 60]



def test_invalid_type():
    with pytest.raises(ValueError):
        Figure("коло", 10)



def test_zero_length():
    with pytest.raises(ValueError):
        Figure("квадрат", 0)



def test_negative_length():
    with pytest.raises(ValueError):
        Figure("квадрат", -5)



@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figures(figure_type):
    figure = Figure(figure_type, 10)
    assert figure.type == figure_type



@pytest.fixture
def square():
    return Figure("квадрат", 10)


def test_square_fixture(square):
    assert square.length == 10
    assert square.type == "квадрат"
