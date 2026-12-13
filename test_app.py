
import pytest
from main import count_vowels



def test_normal_text():
    assert count_vowels("Привіт") == 2



def test_empty_text():
    assert count_vowels("") == 0



def test_numbers():
    assert count_vowels("123456") == 0


def test_ukrainian_text():
    assert count_vowels("Україна") == 4



def test_english_text():
    assert count_vowels("hello") == 2
