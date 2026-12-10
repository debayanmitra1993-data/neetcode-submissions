class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        globalvisits = set()
        maxarea = 0
        for rowidx in range(len(grid)):
            for colidx in range(len(grid[rowidx])):
                if grid[rowidx][colidx] == 1 and (rowidx, colidx) not in globalvisits:
                    localvisits = set()
                    self.recursiondfs(rowidx, colidx, grid, localvisits)
                    if len(localvisits) > maxarea:
                        maxarea = len(localvisits)
                    globalvisits = globalvisits.union(localvisits)
        return maxarea
    
    def recursiondfs(self, rowidx, colidx, grid, localvisits):
        if rowidx < 0 or colidx < 0 or rowidx > len(grid) - 1 or colidx > len(grid[0]) - 1:
            return 
        if (rowidx, colidx) in localvisits:
            return 
        if grid[rowidx][colidx] == 0:
            return 

        localvisits.add((rowidx, colidx))
        self.recursiondfs(rowidx + 1, colidx, grid, localvisits)
        self.recursiondfs(rowidx - 1, colidx, grid, localvisits)
        self.recursiondfs(rowidx, colidx+ 1, grid, localvisits)
        self.recursiondfs(rowidx, colidx-1, grid, localvisits)

        