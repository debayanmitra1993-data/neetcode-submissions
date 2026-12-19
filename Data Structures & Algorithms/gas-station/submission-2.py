class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        cargas = 0
        totalgas = 0
        totalcost = 0
        startidx = 0

        for idx in range(len(gas)):
            gasavail = gas[idx]
            costreqd = cost[idx]

            net = cargas + (gasavail) - costreqd
            if net < 0:
                startidx = idx + 1
                cargas = 0
            else:
                cargas = cargas + (gasavail - costreqd)
            
            totalgas += gasavail
            totalcost += costreqd
        
        if totalgas >= totalcost:
            return startidx
        else:
            return -1