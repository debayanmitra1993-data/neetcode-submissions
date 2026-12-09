class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        out = []
        path = []
        self.dfsbacktrack(n, k, 0, out, path)
        return out
    
    def dfsbacktrack(self, n, k, idx, out, path):
        if k == 0:
            out.append(path.copy())
            return


        for i in range(idx, n - k + 1):
            ele = i + 1
            path.append(ele)
            self.dfsbacktrack(n, k - 1, i + 1, out, path)
            path.pop()