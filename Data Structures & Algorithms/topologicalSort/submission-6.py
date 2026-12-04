class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = {}
        for node in range(n):
            graph[node] = []
        
        for srcnode, destnode in edges:
            graph[srcnode].append(destnode)
        
        # check if cycle exists..
        hascycle = [False]
        path = set()
        visited = set()
        self.dfs(0, graph, hascycle, path, visited)
        if hascycle[0] == True:
            return []
        
        # perform post order DFS...
        visited = set()
        topsort = []
        while len(visited) < n:
            for node in range(n):
                if node not in visited:
                    self.postorderdfs(topsort, visited, graph, node)
        return topsort[::-1]
    
    def postorderdfs(self, topsort, visited, graph, node):
        visited.add(node)

        for childnode in graph[node]:
            if childnode not in visited:
                self.postorderdfs(topsort, visited, graph, childnode)
        
        topsort.append(node)

    
    def dfs(self, node, graph, hascycle, path, visited):
        if hascycle[0] == True:
            return
        
        visited.add(node)
        path.add(node)

        for childnode in graph[node]:
            if childnode in path:
                hascycle[0] = True
                return 
            
            if childnode not in visited:
                self.dfs(childnode, graph, hascycle, path, visited)
        
        path.remove(node)