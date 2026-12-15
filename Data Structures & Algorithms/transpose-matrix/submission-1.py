class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        nrow = len(matrix)
        ncol = len(matrix[0])

        newmatrix = [[0 for _ in range(nrow)] for _ in range(ncol)]

        for rowidx in range(len(matrix)):
            for colidx in range(len(matrix[rowidx])):
                val = matrix[rowidx][colidx]
                newmatrix[colidx][rowidx] = val
        return newmatrix