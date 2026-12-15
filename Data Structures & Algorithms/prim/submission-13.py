import heapq

class Solution:
    def dfs(self, node, vis, graph):
        vis.add(node)
        for childnode, _ in graph[node]:
            if childnode not in vis:
                self.dfs(childnode, vis, graph)


    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        pq = []
        graph = {}
        for node in range(n):
            graph[node] = []
        for src, dest, wt in edges:
            graph[src].append((dest, wt))
            graph[dest].append((src, wt))
        
        vis = set()
        self.dfs(0, vis, graph)
        if len(vis) < n:
            return -1
        
        vis = set()
        vis.add(0)
        for childnode in graph[0]:
            dest, wt = childnode
            heapq.heappush(pq, (wt, 0, dest))

        mstval = 0
        while len(pq) > 0:
            wt, _, node = heapq.heappop(pq)
            if node in vis:
                continue
            
            mstval += wt 
            for childnode in graph[node]:
                dest, wt = childnode
                if dest not in vis:
                    heapq.heappush(pq, (wt, node, dest))
            vis.add(node)
        return mstval