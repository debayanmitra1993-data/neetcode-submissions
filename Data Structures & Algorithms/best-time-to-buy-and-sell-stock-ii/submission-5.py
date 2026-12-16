class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        totp = 0
        for idx in range(1, len(prices)):
            if prices[idx] > prices[idx - 1]:
                totp += prices[idx] - prices[idx - 1]
        return totp

        