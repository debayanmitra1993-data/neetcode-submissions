class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        store = {}
        n = len(nums)
        for ele in nums:
            store[ele] = True
        
        out = []
        for num in range(1, n + 1):
            if num not in store:
                out.append(num)

        return out
