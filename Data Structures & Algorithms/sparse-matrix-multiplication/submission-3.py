class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        m = len(mat1)
        k = len(mat1[0])
        n = len(mat2[0])
        res = [[0 for _ in range(n)] for _ in range(m)]
        mat1store = {}
        mat2store = {}

        for rowidx in range(len(mat1)):
            for colidx in range(len(mat1[rowidx])):
                if mat1[rowidx][colidx] != 0:
                    mat1store[(rowidx, colidx)] = mat1[rowidx][colidx]

        for rowidx in range(len(mat2)):
            for colidx in range(len(mat2[rowidx])):
                if mat2[rowidx][colidx] != 0:
                    mat2store[(rowidx, colidx)] = mat2[rowidx][colidx]
        
        for (r1, c1) in mat1store.keys():
            for (r2, c2) in mat2store.keys():
                if c1 == r2:
                    res[r1][c2] += (mat1store[(r1, c1)]*mat2store[(r2, c2)])
        
        return res

        



        