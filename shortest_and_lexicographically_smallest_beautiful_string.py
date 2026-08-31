
class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        ret = ''
        left = 0 
        right = 0 
        cnt = 0
        if k == 0:
            return '' 
        while right < len(s):
            if s[right] == '1':
                cnt += 1
            right += 1
            while k == cnt:
                print(left, right, cnt)
                if s[left] == '1':
                    cnt -= 1
                left += 1
                if ret == '' or len(ret) > right-left + 1:
                    ret = s[left-1: right]
                elif len(ret) == right - left + 1:
                    ret = min(ret, s[left-1: right])
        return ret
            
                    
if __name__ == "__main__":
    s = Solution()
    print(s.shortestBeautifulSubstring("001110101101101111", 10))