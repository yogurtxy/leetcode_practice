class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        left = len(s)
        right = len(t)
        i = 0 
        j = 0
        if left == 0 and right == 0:
            return True
        while True :
            while i < left and j < right and s[i] != t[j]:
                j += 1
            print(i, j)
            i += 1
            j += 1
            if i >= left:
                return True
            if j >= right:
                return False
     

if __name__ == "__main__":
    s = Solution()
    print(s.isSubsequence("abc", "ahbgdc"))