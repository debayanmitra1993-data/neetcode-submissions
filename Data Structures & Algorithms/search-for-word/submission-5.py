class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        for rowidx in range(len(board)):
            for colidx in range(len(board[rowidx])):
                vis = set()
                boolcond = [False]
                self.dfsbt(rowidx, colidx, board, vis, 0, word, boolcond)
                if boolcond[0] == True:
                    return True
        return boolcond[0]
    
    def dfsbt(self, rowidx, colidx, board, vis, idx, word, boolcond):
        if rowidx < 0 or colidx < 0 or rowidx > len(board)-1 or colidx > len(board[0])- 1:
            return 
        if (rowidx, colidx) in vis:
            return
        if word[idx] != board[rowidx][colidx]:
            return
        if idx == len(word) - 1:
            boolcond[0] = True
            return

        
        vis.add((rowidx, colidx))
        self.dfsbt(rowidx + 1, colidx, board, vis, idx + 1, word, boolcond)
        self.dfsbt(rowidx - 1, colidx, board, vis, idx + 1, word, boolcond)
        self.dfsbt(rowidx, colidx + 1, board, vis, idx + 1, word, boolcond)
        self.dfsbt(rowidx, colidx - 1, board, vis, idx + 1, word, boolcond)
        vis.remove((rowidx, colidx))

        