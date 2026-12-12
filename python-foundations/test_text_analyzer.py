import unittest

from text_analyzer import analyze_text


class TestTextAnalyzer(unittest.TestCase):
    def test_empty_input(self):
        result = analyze_text("")
        self.assertEqual(result["word_count"], 0)
        self.assertEqual(result["most_frequent_words"], [])

    def test_punctuation(self):
        result = analyze_text("Hello, Python! Python.")
        self.assertEqual(result["word_count"], 3)

    def test_repeated_words(self):
        result = analyze_text("Python Python Java")
        self.assertEqual(result["most_frequent_words"][0], ("python", 2))


if __name__ == "__main__":
    unittest.main()
