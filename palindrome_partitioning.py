from typing import List, Optional
class Solution:
    def __init__(self):
        self.res = []
        self.tmp = []
    def partition(self, s: str) -> List[List[str]]:

        self.partition_str(s)

        return self.res
      
    
    def partition_str(self, s):
        sz = len(s)
        if sz <= 0:
            self.res.append(self.tmp[:])
            self.tmp = []
            return 
        if sz == 1:
            self.tmp.append(s)

            self.res.append(self.tmp[:])
            self.tmp = []
            return 
        for idx in range(sz):
            if self.check(s[:idx+1]):
                print(f"palindrome: {s[:idx+1]}")
                self.tmp.append(s[:idx+1])

                print("partition_str: ", s[idx+1:])
                self.partition_str(s[idx+1:])
        
    
    def check(self, s):
        left = 0
        right = len(s) - 1
        print(s, left, right)
        while left < right:
            if s[left] != s[right]:
                return False 
            left += 1
            right -= 1
        
        return True

if __name__ == "__main__":
    s = Solution()
    print(s.partition("aab"))