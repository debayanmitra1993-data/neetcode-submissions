class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        mstack = []
        out = [0]*len(temperatures)

        for idx in range(len(temperatures)):
            temp = temperatures[idx]
            while len(mstack) > 0:
                if temp > mstack[-1][1]:
                    i, t = mstack.pop()
                    out[i] = idx - i
                else:
                    break
            mstack.append((idx, temp))
        return out