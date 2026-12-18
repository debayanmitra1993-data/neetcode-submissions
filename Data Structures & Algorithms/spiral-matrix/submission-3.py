class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        vis = set()
        directions = ["right", "down", "left", "up"]
        currdir = 0
        nrow = len(matrix)
        ncol = len(matrix[0])
        order = []
        r = 0
        c = 0

        while True:
            val = matrix[r][c]
            vis.add((r, c))
            order.append(val)

            r, c, currdir = self.getnextdir(currdir, directions, matrix, r, c, vis)
            if r == -1 and c == -1:
                return order
    
    def getnextdir(self, currdir, dirs, matrix, r, c, vis):
        if currdir == 0:
            if c + 1 > len(matrix[0]) - 1 or (r, c + 1) in vis:
                nextr, nextc, nextdir = r + 1, c, (currdir + 1) % 4
            else:
                nextr, nextc, nextdir = r, c + 1, currdir
        elif currdir == 1:
            if r + 1 > len(matrix) - 1 or (r + 1, c) in vis:
                nextr, nextc, nextdir = r, c - 1, (currdir + 1) % 4
            else:
                nextr, nextc, nextdir = r + 1, c, currdir
        elif currdir == 2:
            if c - 1 < 0 or (r, c - 1) in vis:
                nextr, nextc, nextdir = r - 1, c, (currdir + 1) % 4
            else:
                nextr, nextc, nextdir = r, c - 1, currdir
        elif currdir == 3:
            if r - 1 < 0 or (r - 1, c) in vis:
                nextr, nextc, nextdir = r, c + 1, (currdir + 1) % 4
            else:
                nextr, nextc, nextdir = r - 1, c, currdir

        if (nextr, nextc) in vis or nextr > len(matrix) - 1 or nextr < 0 or nextc > len(matrix[0]) - 1 or nextc < 0:
            return -1, -1, nextdir
        else:
            return nextr, nextc, nextdir    
            