class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dparr = [1]*len(nums)
        globalmax = 1

        for idx in range(len(nums) - 2, -1, -1):
            ele = nums[idx]
            maxval = dparr[idx]

            for jdx in range(idx + 1, len(nums)):
                if ele < nums[jdx]:
                    if 1 + dparr[jdx] > maxval:
                        maxval = 1 + dparr[jdx]
            
            dparr[idx] = maxval
            if maxval > globalmax:
                globalmax = maxval
        return globalmax