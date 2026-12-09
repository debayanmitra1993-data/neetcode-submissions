class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        output = []
        path = []
        vis = set()
        self.dfsbacktrack(nums, output, path, vis)
        return output
    
    def dfsbacktrack(self, nums, output, path, vis):
        if len(vis) == len(nums):
            output.append(path.copy())
            return 

        for idx in range(len(nums)):
            if idx not in vis:
                path.append(nums[idx])
                vis.add(idx)
                self.dfsbacktrack(nums, output, path, vis)
                path.pop()
                vis.remove(idx)
        