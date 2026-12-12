class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxs = s[0]
        maxl = 1

        # odd length case
        for idx in range(len(s)):
            ss, l = self.checkoddpalindrome(idx, s)    
            if l > maxl:
                maxl = l
                maxs = ss
        
        # even length case
        for idx in range(len(s) - 1):
            if s[idx] == s[idx + 1]:
                ss, l = self.checkevenpalindrome(idx, s)
                if l > maxl:
                    maxl = l
                    maxs = ss
        
        return maxs
    
    def checkevenpalindrome(self, idx, s):
        lidx = idx - 1
        ridx = idx + 2
        maxlen = 2
        maxs = s[idx : idx + 2]

        while lidx >= 0 and ridx <= len(s) - 1:
            if s[lidx] != s[ridx]:
                return maxs, maxlen
            else:
                maxlen = ridx - lidx + 1
                maxs = s[lidx : ridx + 1]
            
            lidx -= 1
            ridx += 1
        
        return maxs, maxlen
    
    def checkoddpalindrome(self, idx, s):
        lidx = idx - 1
        ridx = idx + 1
        maxlen = 1
        maxs = s[idx]

        while lidx >= 0 and ridx <= len(s) - 1:
            if s[lidx] != s[ridx]:
                return maxs, maxlen
            else:
                maxlen = ridx - lidx + 1
                maxs = s[lidx : ridx + 1]
            
            lidx -= 1
            ridx += 1
        
        return maxs, maxlen
