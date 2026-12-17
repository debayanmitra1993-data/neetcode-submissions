class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        nrow = len(mat1)
        ncol = len(mat2[0])
        dimsize = len(mat1[0])
        resmat = [[0 for _ in range(ncol)] for _ in range(nrow)]

        for rowidx in range(len(resmat)):
            for colidx in range(len(resmat[rowidx])):
                cellval = 0
                for dimidx in range(dimsize):
                    if mat1[rowidx][dimidx] == 0 or mat2[dimidx][colidx] == 0:
                        continue
                    else:
                        cellval += mat1[rowidx][dimidx]*mat2[dimidx][colidx]
                resmat[rowidx][colidx] = cellval
        return resmat
        