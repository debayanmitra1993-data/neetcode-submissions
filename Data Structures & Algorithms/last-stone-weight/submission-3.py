import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        pq = []
        for stone in stones:
            heapq.heappush(pq, -stone)
        
        while len(pq) >= 2:
            s1 = heapq.heappop(pq)
            s2 = heapq.heappop(pq)
            if s1 == s2:
                pass
            else:
                heapq.heappush(pq, -abs(s1 - s2))
        
        return -pq[0] if len(pq) > 0 else 0