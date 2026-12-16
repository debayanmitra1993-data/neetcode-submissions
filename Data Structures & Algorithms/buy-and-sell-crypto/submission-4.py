class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minprice = prices[0]
        maxp = 0

        for idx in range(1, len(prices)):
            profit = prices[idx] - minprice
            if profit > maxp:
                maxp = profit
            minprice = min(minprice, prices[idx])
        return maxp
        