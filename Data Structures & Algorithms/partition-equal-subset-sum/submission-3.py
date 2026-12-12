class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0 or len(nums) == 1:
            return False
        
        tar = int(sum(nums) // 2)
        
        sumset = set()
        for ele in nums:
            newset = set()
            for exisele in sumset:
                newset.add(ele + exisele)
            sumset.add(ele)
            sumset.update(newset)
            if tar in sumset:
                return True
        return False
            

        


        