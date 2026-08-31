from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_high = [0 for _ in range(n)]
        right_high = [0 for _ in range(n)]
        left_s = []
        right_s = []
        for i in range(n):
            while len(left_s) > 0 and height[i] > left_s[-1]:
                left_s.pop()
            if len(left_s) > 0:
                left_high[i] = left_s[-1]
            if len(left_s) == 0:
                left_s.append(height[i])
        
        for j in range(n-1, -1, -1):
            while len(right_s) > 0 and height[j] > right_s[-1]:
                right_s.pop()
            if len(right_s) > 0:
                right_high[i] = right_s[-1]
            if len(right_s) == 0:
                right_s.append(height[j])
        
        print(left_high)
        print(right_high)
        
        ret = 0 
        for k in range(n):
            ret += max(0, min(left_high[k], right_high[k]) - height[k])
        
        return ret
if __name__ == '__main__':
    solution = Solution()
    height = [0,1,0,2,1,0,1,3,2,1,2,1]
    
    print(solution.trap(height))