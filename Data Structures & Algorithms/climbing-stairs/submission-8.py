class Solution:
    def climbStairs(self, n: int) -> int:
        dparr = [0]*(1 + n)

        dparr[0] = 1
        dparr[1] = 1

        for idx in range(2, len(dparr)):
            dparr[idx] = dparr[idx - 1] + dparr[idx - 2]
        return dparr[-1]