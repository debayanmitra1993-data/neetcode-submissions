class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        minarr = [0]*len(nums)
        maxarr = [0]*len(nums)
        minarr[0] = nums[0]
        maxarr[0] = nums[0]

        for idx in range(1, len(nums)):
            minval = min(
                nums[idx],
                nums[idx] * minarr[idx - 1],
                nums[idx] * maxarr[idx - 1]                      
            )
            maxval = max(
                nums[idx],
                nums[idx] * minarr[idx - 1],
                nums[idx] * maxarr[idx - 1]
            )
        
            minarr[idx] = minval
            maxarr[idx] = maxval
        
        maxsofar = maxarr[0]
        for idx in range(1, len(maxarr)):
            if maxarr[idx] > maxsofar:
                maxsofar = maxarr[idx]
        return maxsofar



        