class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        runningsum = 0
        cnt = 0
        reqd_sum = threshold * k

        for i in range(k):
            runningsum += arr[i]
        
        if runningsum >= reqd_sum:
            cnt += 1
        
        for i in range(k , len(arr)):

            runningsum = runningsum + arr[i] - arr[i - k]
            if runningsum >= reqd_sum:
                cnt += 1
        
        return cnt