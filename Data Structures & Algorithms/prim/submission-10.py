import heapq

class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        graph = {}
        for src, dest, wt in edges:
            if src not in graph:
                graph[src] = []
            if dest not in graph:
                graph[dest] = []
            graph[src].append((dest, wt))
            graph[dest].append((src, wt))
        
        # check if the graph is connected..
        visited = set()
        self.dfs(0, graph, visited)
        if len(visited) < n:
            return -1
        
        pqueue = []
        for childnode, wt in graph[0]:
            heapq.heappush(pqueue, (wt, 0, childnode))
        
        visited = set()
        visited.add(0)
        mstval = 0
        while len(pqueue) > 0:
            wt, src, dest = heapq.heappop(pqueue)
            if dest in visited:
                continue
            else:
                
                mstval += wt
                for childnode, childwt in graph[dest]:
                    if childnode not in visited:
                        heapq.heappush(pqueue, (childwt, dest, childnode))
                visited.add(dest)
        return mstval
                    
    
    def dfs(self, node, graph, visited):
        visited.add(node)

        for childnode, wt in graph[node]:
            if childnode not in visited:
                self.dfs(childnode, graph, visited)
        

        
        