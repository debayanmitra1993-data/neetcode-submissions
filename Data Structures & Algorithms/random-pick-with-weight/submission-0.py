import random

class Solution:

    def __init__(self, w: List[int]):
        self.w = w
        self.compute_cumsum_max_norm()
    
    def compute_cumsum_max_norm(self):
        self.cumw = [0]*len(self.w)
        self.cumw[0] = self.w[0]
        for idx in range(1, len(self.w)):
            self.cumw[idx] = self.cumw[idx - 1] + self.w[idx]
        for idx in range(len(self.cumw)):
            self.cumw[idx] /= self.cumw[-1]

    def pickIndex(self) -> int:
        rv = random.random()
        for i in range(len(self.cumw)):
            if rv <= self.cumw[i]:
                return i
        

# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()