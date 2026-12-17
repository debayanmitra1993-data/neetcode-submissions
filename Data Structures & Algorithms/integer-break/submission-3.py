class Solution:
    def integerBreak(self, n: int) -> int:
        dparr = [0]*(1 + n)

        dparr[1] = 1

        for idx in range(2, len(dparr)):
            startnum = 1
            endnum = idx // 2
            for num in range(startnum, endnum + 1):
                val = max(
                    num * (idx - num),
                    num * dparr[idx - num],
                    dparr[num] * (idx - num),
                    dparr[num] * dparr[idx - num]
                )
                if val > dparr[idx]:
                    dparr[idx] = val
        return dparr[-1]