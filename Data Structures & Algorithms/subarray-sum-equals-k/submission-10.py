class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cumnums = [0]*len(nums)
        cumnums[0] = nums[0]
        for idx in range(1, len(cumnums)):
            cumnums[idx] = nums[idx] + cumnums[idx - 1]
        
        store = {}
        cnt = 0
        for idx in range(len(cumnums)):
            ele = cumnums[idx]
            if ele == k:
                cnt += 1
            if (ele - k) in store:
                cnt += store[ele - k] 
            if ele not in store:
                store[ele] = 0 
            store[ele] += 1
        return cnt
