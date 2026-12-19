class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        maxcap = sum(weights)
        mincap = max(weights)
        least_cap = maxcap
        while mincap <= maxcap:
            this_cap = (mincap + maxcap) // 2
            this_days = self.getdays(this_cap, weights)
            if this_days > days:
                mincap = this_cap + 1
            elif this_days <= days:
                if this_cap < least_cap:
                    least_cap = this_cap
                maxcap = this_cap - 1
        return least_cap

    def getdays(self, cap, weights):
        dayselapsed = 0
        idx = 0
        while idx <= len(weights) - 1:
            weightloaded = 0
            while weightloaded + weights[idx] <= cap and idx <= len(weights) -1:
                weightloaded += weights[idx]
                idx += 1
                if idx > len(weights) - 1:
                    break
            dayselapsed += 1
        return dayselapsed
        

        