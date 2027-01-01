class Solution:
    def missingNumber(self, arr: List[int]) -> int:
        d1 = arr[1] - arr[0]
        d2 = arr[-1] - arr[-2]
        if abs(d1) <= abs(d2):
            d = d1
        elif abs(d1) > abs(d2):
            d = d2
        
        a = arr[0]

        for idx in range(1, len(arr)):
            num = arr[idx]
            if a + d != num:
                return a + d
            else:
                a = a + d
        return a