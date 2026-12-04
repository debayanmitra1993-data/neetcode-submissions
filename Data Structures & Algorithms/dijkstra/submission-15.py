import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        graph = {}
        sp = {}

        for node in range(n):
            sp[node] = float("inf")
        
        for srcnode, destnode, edgewt in edges:
            if srcnode not in graph:
                graph[srcnode] = []
            if destnode not in graph:
                graph[destnode] = []
            graph[srcnode].append((destnode, edgewt))
        
        sp[src] = 0

        pq = []
        for childnode, childwt in graph[src]:
            heapq.heappush(pq, (childwt, childnode))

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