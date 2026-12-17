class TrieNode:
    def __init__(self):
        self.children = {}
        self.isword = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def search(self, word):
        pointer = self.root
        for char in word:
            if char not in pointer.children:
                return False
            pointer = pointer.children[char]
        return pointer.isword       
    
    def insert(self, word):
        pointer = self.root
        for char in word:
            if char not in pointer.children:
                pointer.children[char] = TrieNode()
            pointer = pointer.children[char]
        pointer.isword = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        mytrie = Trie()
        for word in words:
            mytrie.insert(word)

        finalout = []
        for rowidx in range(len(board)):
            for colidx in range(len(board[rowidx])):
                char = board[rowidx][colidx]
                if char in mytrie.root.children:
                    vis = set()
                    self.dfs(rowidx, colidx, vis, mytrie.root, finalout, [], board)
        return list(set(finalout))

    def dfs(self, rowidx, colidx, vis, pointer, finalout, path, board):
        if rowidx < 0 or colidx < 0 or rowidx > len(board) - 1 or colidx > len(board[0]) - 1:
            return 
        if (rowidx, colidx) in vis:
            return 
        if board[rowidx][colidx] not in pointer.children:
            return
        
        char = board[rowidx][colidx]
        vis.add((rowidx, colidx))
        path.append(char)
        if pointer.children[char].isword == True:
            wordformed = "".join(path.copy())
            finalout.append(wordformed)

        self.dfs(rowidx+1,colidx,vis,pointer.children[char], finalout, path, board)
        self.dfs(rowidx-1,colidx,vis,pointer.children[char], finalout, path, board)
        self.dfs(rowidx,colidx+1,vis,pointer.children[char], finalout, path, board)
        self.dfs(rowidx,colidx-1,vis,pointer.children[char], finalout, path, board)
        vis.remove((rowidx, colidx))
        path.pop()
