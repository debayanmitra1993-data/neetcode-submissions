class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if word1 == "" or word2 == "":
            return max(len(word1), len(word2))

        nrow = len(word1) + 1
        ncol = len(word2) + 1

        dpmatrix = [[0 for _ in range(ncol)] for _ in range(nrow)]     
        
        # populate first row
        for colidx in range(1, ncol):
            dpmatrix[0][colidx] = 1 + dpmatrix[0][colidx - 1]
        
        # populate first col
        for rowidx in range(1, nrow):
            dpmatrix[rowidx][0] = 1 + dpmatrix[rowidx - 1][0]

        for rowidx in range(1, nrow):
            for colidx in range(1, ncol):
                if word1[rowidx - 1] == word2[colidx - 1]:
                    dpmatrix[rowidx][colidx] = dpmatrix[rowidx-1][colidx-1]
                else:
                    dpmatrix[rowidx][colidx] = min(
                        1 + dpmatrix[rowidx - 1][colidx],
                        1 + dpmatrix[rowidx][colidx - 1],
                        1 + dpmatrix[rowidx - 1][colidx - 1]
                    )
        return dpmatrix[-1][-1]