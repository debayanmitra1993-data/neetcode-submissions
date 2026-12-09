class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        globalmax = nums[0]
        localmax = nums[0]

        for i in range(1, len(nums)):
            localmax = max(
                nums[i],
                nums[i] + localmax
            )
            if localmax > globalmax:
                globalmax = localmax
        return globalmax