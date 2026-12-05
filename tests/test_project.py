import unittest
from analyzer import TextAnalyzer
from similarity import SimilarityChecker


class TestTextAnalyzer(unittest.TestCase):

    def test_word_count(self):
        analyzer = TextAnalyzer("Python is fun")
        self.assertEqual(analyzer.total_words(), 3)

    def test_palindrome(self):
        analyzer = TextAnalyzer("Level and madam are words")
        self.assertEqual(analyzer.find_palindromes(), ["level", "madam"])

    def test_duplicate_sentences(self):
        analyzer = TextAnalyzer("Hello world. Hello world! Bye.")
        self.assertEqual(analyzer.duplicate_sentences(), [("hello world", 2)])

    def test_jaccard_similarity(self):
        checker = SimilarityChecker()
        score = checker.jaccard_similarity("cat dog", "cat bird")
        self.assertAlmostEqual(score, 1 / 3)

    def test_similarity_matrix(self):
        checker = SimilarityChecker()
        matrix = checker.similarity_matrix(["one two", "one three"])
        self.assertEqual(matrix.shape, (2, 2))
        self.assertAlmostEqual(matrix[0][0], 1.0)


if __name__ == "__main__":
    unittest.main()
