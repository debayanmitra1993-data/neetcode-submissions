class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # get the rowidx first...

        l = 0
        r = len(matrix) - 1

        while l <= r:
            m = (l + r) // 2
            if matrix[m][0] <= target and matrix[m][-1] >= target:
                break
            elif target < matrix[m][0]:
                r = m - 1
            elif target > matrix[m][-1]:
                l = m + 1
        thisrow = m
        # 'm' is the rowidx to search...
        if thisrow >= 0 and thisrow <= len(matrix) - 1:
            l = 0
            r = len(matrix[0]) - 1
            while l <= r:
                m = (l + r)//2
                if matrix[thisrow][m] == target:
                    return True
                elif matrix[thisrow][m] < target:
                    l = m + 1
                elif matrix[thisrow][m] > target:
                    r = m - 1
            return False
        else:
            return False
        