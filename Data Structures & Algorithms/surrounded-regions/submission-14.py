class Solution:
    def solve(self, board: List[List[str]]) -> None:

        # traverse first row
        for colidx in range(len(board[0])):
            if board[0][colidx] == "O":
                visited = set()
                self.dfs(0, colidx, board, visited)
        
        # traverse last col
        for rowidx in range(len(board)):
            if board[rowidx][len(board[0]) - 1] == "O":
                visited = set()
                self.dfs(rowidx, len(board[0]) - 1, board, visited)
        
        # traverse last row
        for colidx in range(len(board[0])):
            if board[len(board) - 1][colidx] == "O":
                visited = set()
                self.dfs(len(board) - 1, colidx, board, visited)

        # traverse first col
        for rowidx in range(len(board)):
            if board[rowidx][0] == "O":
                visited = set()
                self.dfs(rowidx, 0, board, visited)
        
        for rowidx in range(len(board)):
            for colidx in range(len(board[rowidx])):
                if board[rowidx][colidx] == "O":
                    board[rowidx][colidx] = "X"
        
        for rowidx in range(len(board)):
            for colidx in range(len(board[rowidx])):
                if board[rowidx][colidx] == "N":
                    board[rowidx][colidx] = "O"
        
        

    

    def dfs(self, rowidx, colidx, board, visited):
        if rowidx < 0 or colidx < 0 or rowidx > len(board) - 1 or colidx > len(board[0]) - 1:
            return 
        if (rowidx, colidx) in visited:
            return 
        if board[rowidx][colidx] != "O":
            return 
        

        visited.add((rowidx, colidx))
        board[rowidx][colidx] = "N"

        self.dfs(rowidx + 1, colidx, board, visited)
        self.dfs(rowidx - 1, colidx, board, visited)
        self.dfs(rowidx, colidx + 1, board, visited)
        self.dfs(rowidx, colidx - 1, board, visited)


