import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestGoalDecomposer(unittest.TestCase):
    def test_imports(self):
        # We can't strictly unit test the LLM without mocking openai.
        # But we can at least ensure the script loads.
        import goal_decomposer
        self.assertTrue(hasattr(goal_decomposer, 'decompose_goal'))

if __name__ == '__main__':
    unittest.main()
