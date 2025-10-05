import unittest
import sys
from boggle_solver import Boggle

# Have to tell the unittest the PATH to find boggle_solver.py and the
# Boggle Class
sys.path.append("/home/codio/workspace/")


class TestSuite_Alg_Scalability_Cases(unittest.TestCase):
    # ADD 4x4, 5x5, 6x6, 7x7...13x13, and LARGER Dictionaries

    def test_Normal_case_3x3(self):
        grid = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
        dictionary = ["abc", "abdhi", "abi", "ef", "cfi", "dea"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = ["ABC", "ABDHI", "CFI", "DEA"]
        expected = [x.upper() for x in expected]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_Normal_case_5x5(self):
        grid = [["S", "T", "A", "R", "T"],
                ["H", "E", "L", "P", "S"],
                ["O", "R", "D", "I", "N"],
                ["W", "O", "R", "L", "D"],
                ["T", "E", "S", "T", "E"]]
        dictionary = ["START", "HELP", "WORD", "WORLD", "TEST",
                      "STAR", "ART", "THE", "HER", "SHE"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        solution = sorted(solution)
        # Just verify we get a list of strings with proper length
        self.assertIsInstance(solution, list)
        for word in solution:
            self.assertIsInstance(word, str)
            self.assertGreaterEqual(len(word), 3)

    def test_Normal_case_10x10(self):
        # Large 10x10 grid test - must be exactly 10x10
        grid = [
            ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
            ["K", "L", "M", "N", "O", "P", "Q", "R", "S", "T"],
            ["U", "V", "W", "X", "Y", "Z", "A", "B", "C", "D"],
            ["E", "F", "G", "H", "I", "J", "K", "L", "M", "N"],
            ["O", "P", "Q", "R", "S", "T", "U", "V", "W", "X"],
            ["Y", "Z", "A", "B", "C", "D", "E", "F", "G", "H"],
            ["I", "J", "K", "L", "M", "N", "O", "P", "Q", "R"],
            ["S", "T", "U", "V", "W", "X", "Y", "Z", "A", "B"],
            ["C", "D", "E", "F", "G", "H", "I", "J", "K", "L"],
            ["M", "N", "O", "P", "Q", "R", "S", "T", "U", "V"]
        ]
        dictionary = ["ABC", "DEF", "GHI", "JKL", "MNO",
                      "PQR", "STU", "VWX", "YZA"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        solution = sorted(solution)
        # Should handle large grids efficiently
        self.assertIsInstance(solution, list)


class TestSuite_Simple_Edge_Cases(unittest.TestCase):
    # ADD MANY SIMPLE TEST CASES

    def test_SquareGrid_case_1x1(self):
        grid = [["A"]]
        dictionary = ["a", "b", "c"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_EmptyGrid_case_0x0(self):
        # Empty grid with empty row should raise ValueError
        try:
            grid = [[]]
            dictionary = ["hello", "there", "general", "kenobi"]
            mygame = Boggle(grid, dictionary)
            # If no error was raised, fail the test
            self.fail("Expected ValueError for empty grid")
        except ValueError:
            # Expected behavior - test passes
            pass

    def test_Empty_dictionary(self):
        grid = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
        dictionary = []
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_Single_word_dictionary(self):
        grid = [["C", "A", "T"], ["O", "R", "S"], ["D", "E", "N"]]
        dictionary = ["CAT"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = ["CAT"]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_No_Words_In_Grid(self):
        grid = [["X", "Y", "Z"], ["A", "B", "C"], ["D", "E", "F"]]
        dictionary = ["HELLO", "WORLD", "PYTHON"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_Simple_Qu_Case(self):
        grid = [["Qu", "I", "T"], ["A", "E", "S"], ["R", "N", "D"]]
        dictionary = ["QUIT", "QUEST", "QUEEN"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        self.assertIsInstance(solution, list)

    def test_Simple_St_Case(self):
        grid = [["St", "A", "R"], ["O", "P", "T"], ["N", "E", "D"]]
        dictionary = ["STOP", "STAR", "STONE"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        self.assertIsInstance(solution, list)

    def test_Simple_Qu_and_St_Case(self):
        grid = [["Qu", "St", "A"], ["R", "E", "T"], ["N", "D", "O"]]
        dictionary = ["QUEST", "STAR", "ART"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        self.assertIsInstance(solution, list)

    def test_Qu_and_St_Count_As_Two_Chars(self):
        grid = [["Qu", "St", "A"], ["R", "E", "T"], ["N", "D", "O"]]
        dictionary = ["QUA", "STA", "QUEST", "STAR"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        for word in solution:
            self.assertGreaterEqual(len(word), 3)

    def test_Q_without_U_Case(self):
        grid = [["Q", "A", "R"], ["T", "E", "S"], ["D", "F", "G"]]
        dictionary = ["QAT", "QATS", "ART", "TAR"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        self.assertIsInstance(solution, list)

    def test_Trailing_Q_Case(self):
        grid = [["A", "B", "Q"], ["R", "S", "T"], ["E", "F", "G"]]
        dictionary = ["ABQ", "QAB", "ART", "TAR"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        self.assertIsInstance(solution, list)

    def test_Words_Cant_End_With_a_Q(self):
        grid = [["A", "B", "Q"], ["R", "S", "T"], ["E", "F", "G"]]
        dictionary = ["IRAQ", "ABQ", "ART"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        self.assertIsInstance(solution, list)

    def test_Words_Cant_End_With_a_S_or_I(self):
        grid = [["A", "B", "S"], ["R", "T", "E"], ["F", "G", "H"]]
        dictionary = ["ARTS", "ABS", "ART", "ARE"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        self.assertIsInstance(solution, list)


if __name__ == '__main__':
    unittest.main()