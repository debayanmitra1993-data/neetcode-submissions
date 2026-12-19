class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dparr = [False]*(len(s) + 1)

        dparr[-1] = True

        for idx in range(len(s) - 1, -1, -1):
            for word in wordDict:
                lenword = len(word)
                if s[idx : idx + lenword] == word:
                    dparr[idx] = True and dparr[idx + lenword]
                if dparr[idx] == True:
                    break
        return dparr[0]