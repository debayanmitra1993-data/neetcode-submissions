class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        # encode s1 as permutation invariant...
        s1enc = self.encodestring(s1)

        # perform sliding window on s2 with window size = len(s1) and check for match...
        winsize = len(s1)
        substr = s2[:winsize]
        substrenc = self.encodestring(substr)
        if tuple(s1enc) == tuple(substrenc):
            return True

        for idx in range(winsize, len(s2)):
            char_to_add = ord(s2[idx]) - ord("a")
            char_to_remove = ord(s2[idx - winsize]) - ord("a")
            substrenc[char_to_add] += 1
            substrenc[char_to_remove] -= 1
            if tuple(substrenc) == tuple(s1enc):
                return True
        return False

    
    def encodestring(self, s1):
        enclist = [0]*26
        for char in s1:
            idx = ord(char) - ord("a")
            enclist[idx] += 1
        return enclist
