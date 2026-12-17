import heapq

class MedianFinder:
    def __init__(self):
        self.maxheap = []
        self.minheap = []

    def addNum(self, num: int) -> None:

        # step 1 -> push to max heap always
        heapq.heappush(self.maxheap, -num)

        # step2 -> condition based rebalance
        if len(self.maxheap) > 0 and len(self.minheap) > 0:
            if -self.maxheap[0] > self.minheap[0]:
                ele = -heapq.heappop(self.maxheap)
                heapq.heappush(self.minheap, ele)
        
        # step 3 -> Length diff based rebalance
        if len(self.maxheap) - len(self.minheap) > 1:
            ele = -heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap, ele)
        if len(self.minheap) > len(self.maxheap):
            ele = heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap, -ele)
        
    def findMedian(self) -> float:
        if len(self.maxheap) > len(self.minheap):
            return -self.maxheap[0]
        else:
            return 0.5*(-self.maxheap[0] + self.minheap[0])

        
        