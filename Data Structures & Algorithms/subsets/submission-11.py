class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        path = []
        self.dfsbacktrack(0, nums, output, path)
        return output
    
    def dfsbacktrack(self, idx, nums, output, path):
        if idx > len(nums) - 1:
            output.append(path.copy())
            return     

        # include..
        path.append(nums[idx])
        self.dfsbacktrack(idx + 1, nums, output, path)

        # exclude..
        path.pop()
        self.dfsbacktrack(idx + 1, nums, output, path)