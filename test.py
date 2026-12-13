
import unittest
from main import count_vowels


class TestVowels(unittest.TestCase):

    # Перевірка звичайного тексту
    def test_normal_text(self):
        self.assertEqual(count_vowels("Привіт"), 2)

    # Перевірка порожнього рядка
    def test_empty_text(self):
        self.assertEqual(count_vowels(""), 0)

    # Перевірка рядка з цифрами
    def test_numbers(self):
        self.assertEqual(count_vowels("123456"), 0)

    # Перевірка українських літер
    def test_ukrainian_text(self):
        self.assertEqual(count_vowels("Україна"), 4)

    # Перевірка англійського тексту
    def test_english_text(self):
        self.assertEqual(count_vowels("hello"), 2)


if __name__ == "__main__":
    unittest.main()
