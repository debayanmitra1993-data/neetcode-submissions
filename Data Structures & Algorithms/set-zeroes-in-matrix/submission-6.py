class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        nzrows = set()
        nzcols = set()
        for rowidx in range(len(matrix)):
            for colidx in range(len(matrix[rowidx])):
                if matrix[rowidx][colidx] == 0:
                    nzrows.add(rowidx)
                    nzcols.add(colidx)
    
        for rowidx in nzrows:
            self.setrowzero(rowidx, matrix)
        for colidx in nzcols:
            self.setcolzero(colidx, matrix)
    
    def setrowzero(self, rowidx, matrix):
        for colidx in range(len(matrix[rowidx])):
            matrix[rowidx][colidx] = 0
    
    def setcolzero(self, colidx, matrix):
        for rowidx in range(len(matrix)):
            matrix[rowidx][colidx] = 0
    

        

        
        