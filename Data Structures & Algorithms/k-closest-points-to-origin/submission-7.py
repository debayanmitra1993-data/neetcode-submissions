import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxheap = []
        for idx in range(len(points)):
            x, y = points[idx]
            dist = -((x**2) + (y**2))
            if len(maxheap) < k:
                heapq.heappush(maxheap, (dist, x, y))
            else:
                if dist > maxheap[0][0]:
                    _, _, _ = heapq.heappop(maxheap)
                    heapq.heappush(maxheap, (dist, x, y))
        return [[y,z] for x,y,z in maxheap]