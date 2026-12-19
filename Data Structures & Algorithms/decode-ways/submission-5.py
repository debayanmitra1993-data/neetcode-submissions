class Solution:
    def numDecodings(self, s: str) -> int:
        dparr = [0]*len(s)
        if s[-1] == "0":
            dparr[-1] = 0
        else:
            dparr[-1] = 1
        
        
        for idx in range(len(dparr) -2, -1, -1):
            ele = s[idx]
            if ele == "0":
                dparr[idx] = 0
            else:
                dparr[idx] = dparr[idx + 1]
                intval = int(s[idx : idx + 2])
                if intval >= 1 and intval <= 26:
                    if idx + 2 > len(dparr) - 1:
                        dparr[idx] += 1
                    else:
                        dparr[idx] += dparr[idx + 2]
        return dparr[0]       

        