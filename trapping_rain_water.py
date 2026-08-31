from typing import List
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        next_high = [0 for _ in range(n)]
        s = []
        for i in range(n-1, -1, -1):
            if len(s) == 0 or height[s[-1]] >= height[i]:
                next_high[i] = s[-1] if len(s) > 0 else i
            else:
                while len(s) > 0 and height[s[-1]] < height[i]:
                    s.pop()
                next_high[i] = s[-1] if len(s) > 0 else i
            s.append(i)
        
        print(next_high)
        ret = 0 
        j = 0
        while j < n:
            if next_high[j] == j:
                j += 1
                continue
            ret += (next_high[j] - j - 1) * min(height[next_high[j]], height[j]) - sum(height[j+1:next_high[j]])
            print(j, next_high[j], (next_high[j] - j - 1), min(height[next_high[j]], height[j]), sum(height[j+1:next_high[j]]))
            j = next_high[j]


        return ret
        
if __name__ == "__main__":
    s = Solution()
    height = [4, 2, 3]
    print(height)
    print(list(range(len(height))))
    print(s.trap(height=height)) 

