class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        dparr = [0]*(1 + capacity)

        for cap in range(1, len(dparr)):
            maxp = 0
            for idx in range(len(weight)):
                item_wt = weight[idx]
                item_p = profit[idx]
                if item_wt <= cap:
                    p = item_p + dparr[cap - item_wt]
                else:
                    p = 0
                if p > maxp:
                    maxp = p
            dparr[cap] = maxp
        return dparr[-1]