class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        mytrie = Trie()
        for word in words:
            mytrie.insert(word)
        output = []

        for rowidx in range(len(board)):
            for colidx in range(len(board[rowidx])):
                char = board[rowidx][colidx]
                if char in mytrie.root.children:
                    visited = set()
                    path = []
                    self.dfs(rowidx, colidx, board, visited, mytrie.root, output, path)
        
        return list(set(output))
    
    def dfs(self, rowidx, colidx, board, visited, pointer, output, path):
        if rowidx < 0 or colidx < 0 or rowidx > len(board) - 1 or colidx > len(board[0]) - 1:
            return
        if (rowidx, colidx) in visited:
            return 
        
        char = board[rowidx][colidx] 
        if char in pointer.children:
            visited.add((rowidx, colidx))
            path.append(char)
            pointer = pointer.children[char]
            if pointer.isword == True:
                output.append("".join(path))

            self.dfs(rowidx + 1, colidx, board, visited, pointer, output, path)
            self.dfs(rowidx - 1, colidx, board, visited, pointer, output, path)
            self.dfs(rowidx, colidx + 1, board, visited, pointer, output, path)
            self.dfs(rowidx, colidx - 1, board, visited, pointer, output, path)

            visited.remove((rowidx, colidx))
            path.pop()
            

class TrieNode:
    def __init__(self):
        self.children = {}
        self.isword = False
    
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        pointer = self.root
        for char in word:
            if char not in pointer.children:
                pointer.children[char] = TrieNode()
            pointer = pointer.children[char]
        pointer.isword = True
    
    def search(self, word):
        pointer = self.root
        for char in word:
            if char not in pointer.children:
                return False
            pointer = pointer.children[char]
        return pointer.isword