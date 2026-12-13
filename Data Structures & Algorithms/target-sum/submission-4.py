class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        totsum = sum(nums)
        m = 1 + (2*totsum)
        if target > totsum or target < -totsum:
            return 0

        dpmatrix = [[0 for _ in range(m)] for _ in range(len(nums))]

        c_idx = totsum
        dpmatrix[0][c_idx + nums[0]] += 1
        dpmatrix[0][c_idx - nums[0]] += 1

        for rowidx in range(len(dpmatrix) - 1):
            ele = nums[rowidx + 1]
            for colidx in range(len(dpmatrix[rowidx])):
                if dpmatrix[rowidx][colidx] > 0:
                    dpmatrix[rowidx + 1][colidx - ele] += dpmatrix[rowidx][colidx]
                    dpmatrix[rowidx + 1][colidx + ele] += dpmatrix[rowidx][colidx]
        
        return dpmatrix[-1][target + c_idx]