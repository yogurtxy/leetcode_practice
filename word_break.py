from typing import List

class Solution:
    def __init__(self):
        self.memo = {}
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        wordDict = set(wordDict)
        res = self.dfs(wordDict, s)
        
        return res
        
    def dfs(self, wordDict, s):
        if not s:
            return True
        
        res = False
        for i in range(1, len(s) + 1):
            if s[:i] in wordDict:
                self.memo[s[:i]] = True
                if s[i:] in self.memo:
                    res = self.memo[s[i:]] or res
                else:
                    res = self.dfs(wordDict, s[i:]) or res
                    self.memo[s[i:]] = res
            else:
                self.memo[s[:i]] = False
        return res

if __name__ == '__main__':
    solution = Solution()

    s = "catsandogcat"
    wordDict = ["cats","dog","sand","and","cat","an"]

    print(solution.wordBreak(s, wordDict))