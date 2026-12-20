import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        store = {}
        for task in tasks:
            if task not in store:
                store[task] = 0
            store[task] += 1
        
        mypq = [] 
        for task in store.keys():
            taskcnt = store[task]
            heapq.heappush(mypq, (-taskcnt, task))
        
        
        maxtaskcnt, _ = heapq.heappop(mypq)
        maxtaskcnt = -maxtaskcnt
        ans = (maxtaskcnt*(n + 1)) - n
        while len(mypq) > 0:
            if -mypq[0][0] == maxtaskcnt:
                _, _ = heapq.heappop(mypq)
                ans += 1
            else:
                break
        return max(ans, len(tasks))
        


        