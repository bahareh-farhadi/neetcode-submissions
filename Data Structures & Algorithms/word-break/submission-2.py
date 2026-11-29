class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        dp = [False] * (len(s) + 1)
        dp[-1] = True
        for i in range(len(dp) - 2, -1, -1):
            for j in range(i, len(s)):
                if s[i:j+1] in word_set:
                    dp[i] = dp[j+1]
                    if dp[i]:
                        break
        return dp[0]
            
        