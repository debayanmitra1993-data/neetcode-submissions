import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k_min = 1
        k_max = sum(piles)
        best_k = k_max
        while k_min <= k_max:
            my_k = (k_min + k_max) // 2
            my_h = self.gethrs(my_k, piles)
            if my_h <= h:
                best_k = my_k
                k_max = my_k - 1
            elif my_h > h:
                k_min = my_k + 1
        return best_k     

    def gethrs(self, k, piles):
        tothrcount = 0
        for pile in piles:
            tothrcount += math.ceil(pile / k)
        return tothrcount