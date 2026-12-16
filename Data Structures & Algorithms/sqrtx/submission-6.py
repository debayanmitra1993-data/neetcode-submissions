class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x
        answer = (l + x)//2

        while l <= r:
            m = (l + r)//2
            if m*m == x:
                return m
            elif m*m < x:
                l = m + 1
                answer = m
            elif m*m > x:
                r = m - 1
        return answer
        