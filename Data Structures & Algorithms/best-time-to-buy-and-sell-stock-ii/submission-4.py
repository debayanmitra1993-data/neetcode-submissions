class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dparr = [0]*len(prices)

        for idx in range(len(dparr) - 2, -1, -1):
            for jdx in range(idx + 1, len(dparr)):
                if prices[jdx] >= prices[idx]:
                    dparr[idx] = prices[jdx] - prices[idx] + dparr[jdx]
                    break
            dparr[idx] = max(dparr[idx], dparr[idx + 1])
        return dparr[0]