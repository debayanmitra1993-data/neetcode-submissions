class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x : x[0])
        stack = []

        while len(intervals) > 0:
            if len(stack) == 0:
                stack.append(intervals.pop())
                continue

            
            if intervals[-1][1] < stack[-1][0]:
                # no merge required
                stack.append(intervals.pop())
            else:
                # merge required
                newinterval = [intervals[-1][0], max(intervals[-1][1], stack[-1][1])]
                intervals.pop()
                stack.pop()
                intervals.append(newinterval)
        return stack

        