def cap_text(text):
    # Input a string
    # Output the capitalized string
    return text.title()

print(cap_text('hello world'))  # Example usage

import unittest
import cap


class TestCap(unittest.TestCase):

    def test_one_word(self):
        text = 'python'
        result = cap.cap_text(text)
        self.assertEqual(result, 'Python')

    def test_multiple_words(self):
        text = 'monty python'
        result = cap.cap_text(text)
        self.assertEqual(result, 'Monty Python')


if __name__ == '__main':
    unittest.main()
