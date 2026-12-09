from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        mq = deque()
        output = []

        for idx in range(len(nums)):
            ele = nums[idx]

            # check if front of the queue is out of bounds...if yes, dequeue it.
            if len(mq) > 0:
                if mq[0][0] <= idx - k:
                    _, _ = mq.popleft()
            
            while len(mq) > 0:
                if ele >= mq[-1][1]:
                    _, _ = mq.pop()
                else:
                    break
            mq.append((idx, ele))

            if idx >= k - 1:
                output.append(mq[0][1])
        return output
