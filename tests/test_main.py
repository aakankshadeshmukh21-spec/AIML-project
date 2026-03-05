import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from main import preprocess, recommend_quotes

class TestQuotesRecommendation(unittest.TestCase):

    def test_preprocess(self):
        result = preprocess("Hello, the world!")
        self.assertIsInstance(result, set)
        self.assertIn('hello', result)
        self.assertNotIn(',', result)
        self.assertNotIn('the', result)  # stopword

    def test_recommend_quotes(self):
        recs = recommend_quotes("motivation", top_n=2)
        self.assertEqual(len(recs), 2)
        self.assertIn('quote', recs[0])
        self.assertIn('author', recs[0])

if __name__ == '__main__':
    unittest.main()