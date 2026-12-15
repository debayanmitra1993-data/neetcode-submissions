class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        nrow = len(matrix)
        ncol = len(matrix[0])

        newmatrix = [[0 for _ in range(nrow)] for _ in range(ncol)]

        for rowidx in range(len(matrix)):
            for colidx in range(len(matrix[rowidx])):
                val = matrix[rowidx][colidx]
                newmatrix[colidx][nrow - 1 - rowidx] = val
        matrix[:] = newmatrix