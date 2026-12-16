import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = {}
        mincost = {}

        for node in range(n):
            graph[node] = []
            mincost[node] = float("inf")

        for srcnode, destnode, cost in flights:
            graph[srcnode].append((destnode, cost))
        
        pq = []
        heapq.heappush(pq, (0, src))

        for stop in range(k + 2):   
            newpq = []
            while len(pq) > 0:
                cost, node = heapq.heappop(pq)
                if cost < mincost[node]:
                    mincost[node] = cost
                    for childnode, childcost in graph[node]:
                        heapq.heappush(newpq, (cost + childcost, childnode))
            pq = newpq.copy()
        
        
        return mincost[dst] if mincost[dst] != float("inf") else -1
            
        