class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        found = [False]
        for rowidx in range(len(board)):
            for colidx in range(len(board[rowidx])):
                if board[rowidx][colidx] == word[0]:
                    visited = set()
                    self.dfsbacktrack(rowidx, colidx, board, word, 0, visited, found)
                    if found[0] == True:
                        return True
        return found[0]
    
    def dfsbacktrack(self, rowidx, colidx, board, word, wordidx, visited, found):
        if found[0] == True:
            return 

        if rowidx < 0 or colidx < 0 or rowidx > len(board) - 1 or colidx > len(board[0]) - 1:
            return 
        
        if (rowidx, colidx) in visited:
            return 

        if board[rowidx][colidx] != word[wordidx]:
            return 
        
        visited.add((rowidx, colidx))
        if wordidx == len(word) - 1:
            found[0] = True
            visited.remove((rowidx, colidx))
            return         
        
        self.dfsbacktrack(rowidx + 1, colidx, board, word, wordidx + 1, visited, found)
        self.dfsbacktrack(rowidx - 1, colidx, board, word, wordidx + 1, visited, found)
        self.dfsbacktrack(rowidx, colidx + 1, board, word, wordidx + 1, visited, found)
        self.dfsbacktrack(rowidx, colidx - 1, board, word, wordidx + 1, visited, found)

        visited.remove((rowidx, colidx))