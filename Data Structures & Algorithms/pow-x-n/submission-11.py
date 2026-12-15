class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        elif n < 0:
            n = -n
            x = 1/x
        else:
            pass
        
        answer = 1
        while n >= 1:
            if n % 2 == 0:
                x = x * x
            elif n % 2 != 0:
                answer = answer * x
                x = x * x
            n = n // 2
        return answer

        
        

            


        