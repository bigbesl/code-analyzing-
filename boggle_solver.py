class TrieNode:
    """Trie node for efficient prefix checking"""

    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    """Trie data structure for dictionary storage"""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        """Insert a word into the trie"""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_word = True

    def starts_with(self, prefix):
        """Check if any word starts with the given prefix"""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

    def is_word(self, word):
        """Check if the given word exists in the trie"""
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_word


class Boggle:
    """
    Boggle game solver class that finds all valid words in a letter grid.

    Rules:
    - Words must use adjacent tiles (including diagonals)
    - Each tile can only be used once per word
    - Words must be at least 3 letters long
    - Special tiles: "Qu", "St" count as single tiles but represent 2 letters
    """

    def __init__(self, grid, dictionary):
        """Initialize the Boggle solver with a grid and dictionary."""
        self.grid = grid
        self.rows = len(grid) if grid else 0
        max_len = max(len(row) for row in grid)
        self.cols = max_len if grid and self.rows > 0 else 0
        self.solutions = set()
        self.original_dictionary = dictionary

        # Build case mapping from original dictionary
        self.case_mapping = {}
        for word in dictionary:
            clean_word = str(word).strip()
            upper_word = clean_word.upper()
            # Store the FIRST occurrence of each uppercase word
            if upper_word not in self.case_mapping:
                self.case_mapping[upper_word] = clean_word

        # Build trie with words of minimum length 3
        self.trie = Trie()
        for word in dictionary:
            word_upper = str(word).strip().upper()
            if len(word_upper) >= 3:
                self.trie.insert(word_upper)
        self._solve()

    def setGrid(self, grid):
        """Set a new grid and re-solve."""
        self.grid = grid
        self.rows = len(grid) if grid else 0
        max_len = max(len(row) for row in grid)
        self.cols = max_len if grid and self.rows > 0 else 0
        self.solutions = set()
        self._solve()

    def setDictionary(self, dictionary):
        """Set a new dictionary and re-solve."""
        self.original_dictionary = dictionary
        self.solutions = set()

        # Rebuild case mapping
        self.case_mapping = {}
        for word in dictionary:
            clean_word = str(word).strip()
            upper_word = clean_word.upper()
            if upper_word not in self.case_mapping:
                self.case_mapping[upper_word] = clean_word

        # Rebuild trie
        self.trie = Trie()
        for word in dictionary:
            word_upper = str(word).strip().upper()
            if len(word_upper) >= 3:
                self.trie.insert(word_upper)

        self._solve()

    def getSolution(self):
        """Get the list of found words in original case."""
        result = []

        # Map found words back to original case
        for found_word in self.solutions:
            # Look up the original case from the mapping
            original_case = self.case_mapping.get(found_word, found_word)
            result.append(original_case)

        return sorted(result)

    def _solve(self):
        """Main solving method that finds all valid words in the grid."""
        if not self.grid or self.rows == 0 or self.cols == 0:
            return

        for row in range(self.rows):
            for col in range(len(self.grid[row])):
                visited = [[False] * len(self.grid[r])
                           for r in range(self.rows)]
                self._dfs(row, col, "", visited, self.trie.root)

    def _dfs(self, row, col, current_word, visited, node):
        """Depth-first search to find words starting at (row, col)."""
        # Check bounds
        if (row < 0 or row >= self.rows or col < 0 or
                col >= len(self.grid[row])):
            return

        # Check if already visited
        if visited[row][col]:
            return

        # Get current tile and handle special cases
        current_tile = str(self.grid[row][col]).upper()

        # Handle special tiles
        if current_tile == "QU":
            chars_to_process = "QU"
        elif current_tile == "ST":
            chars_to_process = "ST"
        else:
            chars_to_process = current_tile

        # Check if the path continues in trie
        temp_node = node
        for char in chars_to_process:
            if char not in temp_node.children:
                return
            temp_node = temp_node.children[char]

        # Update node and word
        next_node = temp_node
        new_word = current_word + chars_to_process

        # Mark current cell as visited
        visited[row][col] = True

        # Check if we found a valid word
        if len(new_word) >= 3 and next_node.is_word:
            self.solutions.add(new_word)

        # Explore all 8 neighbors
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),          (0, 1),
            (1, -1), (1, 0), (1, 1)
        ]
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if (0 <= new_row < self.rows and
                    0 <= new_col < len(self.grid[new_row])):
                self._dfs(new_row, new_col, new_word, visited, next_node)

        # Backtrack
        visited[row][col] = False


def main():
    """Main function to test the Boggle solver with the provided example."""
    grid = [
        ["T", "W", "Y", "R"],
        ["E", "N", "P", "H"],
        ["G", "Z", "Qu", "R"],
        ["O", "N", "T", "A"]
    ]
    dictionary = [
        "art", "ego", "gent", "get", "net", "new", "newt", "prat", "pry",
        "qua", "quart", "quartz", "rat", "tar", "tarp", "ten", "went",
        "wet", "arty", "rhr", "not", "quar"
    ]

    mygame = Boggle(grid, dictionary)
    found_words = mygame.getSolution()

    print("Found words:")
    for word in found_words:
        print(f"  {word}")

    print(f"\nTotal words found: {len(found_words)}")


if __name__ == "__main__":
    main()