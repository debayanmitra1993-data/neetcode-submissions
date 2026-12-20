class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # 'm' refers to first idx in the rotated array.. 
        if nums[0] <= nums[-1]:
            m = 0
        else:
            l = 0
            r = len(nums) -1 
            while l <= r:
                m = (l + r) // 2
                if m != 0:
                    if nums[m] < nums[m - 1]:
                        break
                
                if nums[m] > nums[-1]:
                    l = m + 1
                elif nums[m] < nums[-1]:
                    r = m - 1
        
        l = m
        N = len(nums)
        r = m + N - 1
        found = False
        while l <= r:
            m = (l + r) // 2
            if m > N - 1:
                midval = nums[m - N]
            else:
                midval = nums[m]
            

            if midval == target:
                found = True
                break
            elif midval > target:
                r = m - 1
            elif midval < target:
                l = m + 1
        
        if found == False:
            return -1
        else:
            if m > N - 1:
                return m - N
            else:
                return m
        