class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dpmatrix = [[0 for _ in range(1 + amount)] for _ in range(len(coins))]
        for rowidx in range(len(dpmatrix)):
            dpmatrix[rowidx][0] = 1

        for colidx in range(len(dpmatrix[0])):
            if colidx % coins[0] == 0:
                dpmatrix[0][colidx] = 1
        
        for rowidx in range(1, len(dpmatrix)):
            coin = coins[rowidx]
            for colidx in range(1, len(dpmatrix[rowidx])):
                if coin > colidx:
                    dpmatrix[rowidx][colidx] = dpmatrix[rowidx - 1][colidx]
                else:
                    dpmatrix[rowidx][colidx] = dpmatrix[rowidx - 1][colidx] + dpmatrix[rowidx][colidx - coin]           
        return dpmatrix[-1][-1]

        