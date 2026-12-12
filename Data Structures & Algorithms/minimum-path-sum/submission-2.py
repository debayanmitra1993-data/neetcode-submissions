class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        n_row = len(grid)
        n_col = len(grid[0])
        dpmatrix = [[0 for _ in range(n_col)] for _ in range(n_row)]
        dpmatrix[-1][-1] = grid[-1][-1]

        # populate last row
        for colidx in range(n_col - 2, -1, -1):
            dpmatrix[n_row - 1][colidx] = grid[n_row - 1][colidx] + dpmatrix[n_row - 1][colidx + 1]

        # populate last col
        for rowidx in range(n_row - 2, -1, -1):
            dpmatrix[rowidx][n_col - 1] = grid[rowidx][n_col - 1] + dpmatrix[rowidx + 1][n_col - 1]
        
        for rowidx in range(n_row - 2, -1, -1):
            for colidx in range(n_col - 2, -1, -1):
                dpmatrix[rowidx][colidx] = min(
                    dpmatrix[rowidx + 1][colidx],
                    dpmatrix[rowidx][colidx + 1]
                ) + grid[rowidx][colidx]
        return dpmatrix[0][0]