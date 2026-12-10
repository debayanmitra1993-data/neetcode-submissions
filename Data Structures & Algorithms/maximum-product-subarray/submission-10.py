class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        localmin = nums[0]
        localmax = nums[0]
        globalmax = nums[0]

        for idx in range(1, len(nums)):
            lmi = min(
                nums[idx],
                nums[idx] * localmin,
                nums[idx] * localmax
            )

            lma = max(
                nums[idx],
                nums[idx] * localmin,
                nums[idx] * localmax
            )

            localmin = lmi
            localmax = lma

            if localmax > globalmax:
                globalmax = localmax
        return globalmax



        