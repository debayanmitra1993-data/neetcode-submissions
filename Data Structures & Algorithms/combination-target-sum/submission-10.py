class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output = []
        path = []
        self.dfsbacktrack(nums, target, 0, output, path)
        return output
    
    def dfsbacktrack(self, nums, target, idx, output, path):
        if target == 0:
            output.append(path.copy())
            return           

        for i in range(idx, len(nums)):
            ele = nums[i]
            if ele <= target:
                path.append(ele)
                self.dfsbacktrack(nums, target - ele, i, output, path)
                path.pop()
        
