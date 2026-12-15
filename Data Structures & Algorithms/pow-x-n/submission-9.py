class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        elif n > 0:
            return self.recursion(x, n)
        elif n < 0:
            return 1/self.recursion(x, -n)
    
    def recursion(self,x,n):
        if n == 1:
            return x
        
        if n % 2 == 0:
            getval = self.recursion(x, n // 2)
            return getval * getval
        else:
            getval = self.recursion(x, (n - 1)//2)
            return getval * getval * x
