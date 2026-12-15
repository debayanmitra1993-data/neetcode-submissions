import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        graph = {}
        sp = {}
        for node in range(n):
            graph[node] = []
            sp[node] = float("inf")
        for srcnode, destnode, wt in edges:
            graph[srcnode].append((destnode, wt))
        
        pq = [] # (sp, node)
        heapq.heappush(pq, (0, src))

        while len(pq) > 0:
            wt, node = heapq.heappop(pq)
            if wt < sp[node]:
                sp[node] = wt
                for childnode, childwt in graph[node]:
                    heapq.heappush(pq, (childwt + wt, childnode))
        for node in sp.keys():
            if sp[node] == float("inf"):
                sp[node] = -1
        return sp