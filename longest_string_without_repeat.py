class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ret = 0 
        left = 0 
        right = 0 
        n = len(s)
        m = {}
        print(n)
        while right < n:
            if s[right] not in m:
                m[s[right]] = 1
            else:
                m[s[right]] += 1
                # print(right, left)
                ret = max(ret, right - left)
            
            while m[s[right]] > 1:
                m[s[left]] -= 1
                left += 1 
            right += 1
        ret = max(ret, right - left)
        return ret

if __name__ == '__main__':
    solution = Solution()
    # s = "abcabcbb"
    s = " "
    print(solution.lengthOfLongestSubstring(s))