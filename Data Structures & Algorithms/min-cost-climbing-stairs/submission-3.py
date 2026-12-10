class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dparr = [0]*len(cost)

        dparr[-1] = cost[-1]
        dparr[-2] = cost[-2]

        for idx in range(len(cost) -3, -1, -1):
            dparr[idx] = cost[idx] + min(
                dparr[idx + 1],
                dparr[idx + 2]
            )
        return min(dparr[0], dparr[1])
