class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dpmatrix = [float("inf") for _ in range(1 + amount)]
        dpmatrix[0] = 0

        for colidx in range(1, len(dpmatrix)):
            for coin in coins:
                if coin <= colidx:
                    dpmatrix[colidx] = min(
                        dpmatrix[colidx],
                        1 + dpmatrix[colidx - coin]
                    )
        return dpmatrix[-1] if dpmatrix[-1] != float("inf") else -1


        
        


        