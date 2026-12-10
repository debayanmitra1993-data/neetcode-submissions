from collections import deque

class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        if grid[0][0] == 1 or grid[-1][-1] == 1:
            return -1
        
        bfsq = deque()
        visited = set()
        bfsq.append((0, 0, 0))
        visited.add((0, 0))

        while len(bfsq) > 0:

            rowidx, colidx, depth = bfsq.popleft()
            if rowidx == len(grid) - 1 and colidx == len(grid[0]) - 1:
                return depth
            
            # add childnodes to queue and visited..
            if self.isvalidcell(rowidx + 1, colidx, visited, grid):
                visited.add((rowidx + 1, colidx))
                bfsq.append((rowidx + 1, colidx, depth + 1))
            if self.isvalidcell(rowidx , colidx+ 1, visited, grid):
                visited.add((rowidx, colidx + 1))
                bfsq.append((rowidx, colidx + 1, depth + 1))
            if self.isvalidcell(rowidx, colidx- 1, visited, grid):
                visited.add((rowidx, colidx-1))
                bfsq.append((rowidx, colidx - 1, depth + 1))
            if self.isvalidcell(rowidx - 1 , colidx, visited, grid):
                visited.add((rowidx - 1, colidx))
                bfsq.append((rowidx- 1, colidx, depth + 1))

            
        return -1
    
    def isvalidcell(self, rowidx, colidx, visited, grid):
        if rowidx < 0 or colidx < 0 or rowidx > len(grid) - 1 or colidx > len(grid[0]) - 1:
            return False
        if grid[rowidx][colidx] == 1:
            return False
        if (rowidx, colidx) in visited:
            return False
        
        return True

            

            

