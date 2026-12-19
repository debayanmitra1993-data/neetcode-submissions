class Solution:
    def numSquares(self, n: int) -> int:
        dparr = [float("inf")]*(1 + n)

        dparr[1] = 1

        for num in range(2, len(dparr)):
            if math.sqrt(num) == math.floor(math.sqrt(num)) and math.sqrt(num) == math.ceil(math.sqrt(num)):
                dparr[num] = 1
            else:
                for ps in range(1, 1 + math.floor(math.sqrt(num))):
                    dparr[num] = min(
                        dparr[num],
                        1 + dparr[num - (ps*ps)]
                    ) 
        return dparr[-1]
