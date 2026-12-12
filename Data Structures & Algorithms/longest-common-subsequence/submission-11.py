class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1 = len(text1)
        n2 = len(text2)

        dpmatrix = [[0 for _ in range(n1)] for _ in range(n2)]
        
        if text1[0] == text2[0]:
            dpmatrix[0][0] = 1
        
        # initialize first row
        for colidx in range(1, n1):
            if text2[0] == text1[colidx]:
                dpmatrix[0][colidx] = 1
            else:
                dpmatrix[0][colidx] = dpmatrix[0][colidx - 1]
        
        # initialize first col
        for rowidx in range(1, n2):
            if text1[0] == text2[rowidx]:
                dpmatrix[rowidx][0] = 1
            else:
                dpmatrix[rowidx][0] = dpmatrix[rowidx - 1][0]
        
        for rowidx in range(1, n2):
            for colidx in range(1, n1):
                if text1[colidx] == text2[rowidx]:
                    dpmatrix[rowidx][colidx] = 1 + dpmatrix[rowidx - 1][colidx - 1]
                else:
                    dpmatrix[rowidx][colidx] = max(
                        dpmatrix[rowidx - 1][colidx],
                        dpmatrix[rowidx][colidx - 1]
                    )

        return dpmatrix[-1][-1]