from typing import List

# class Solution:
#     def largestRectangleArea(self, heights: List[int]) -> int:
#         # [2, 1, 5, 6, 2, 3]
#         # [-1]
#         # [1]
#         sz = len(heights)
#         left_ = [-1 for m in range(sz)]
#         right_ = [sz  for n in range(sz)]
#         left_s = []
#         right_s = []
#         for i in range(sz):
#             while left_s and heights[left_s[-1]] >= heights[i]:
#                 left_s.pop()
            
#             if left_s:
#                 left_[i] = left_s[-1]
#             left_s.append(i)

#         for j in range(sz-1, -1, -1):
#             while right_s and heights[right_s[-1]] >= heights[j]:
#                 right_s.pop()
                
#             if right_s:
#                 right_[j] = right_s[-1]
#             right_s.append(j)

#         print(left_)
#         print(right_)
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        right_stack = []
        left_stack = []
        right_res = []
        left_res = []
        right = n - 1
        while right >= 0:
            if len(right_stack) == 0:
                right_stack.append(right)
                right_res.append(n)
            elif right >= 0 and heights[right_stack[-1]] >= heights[right]:
                while len(right_stack) > 0 and heights[right_stack[-1]] >= heights[right]:
                    right_stack.pop()
                if len(right_stack) == 0:
                    right_res.append(n)
                else:
                    right_res.append(right_stack[-1])
                right_stack.append(right)
            else:
                right_res.append(right_stack[-1])
                right_stack.append(right)
            right -= 1
        
        left = 0 
        while left < n: 
            # print(left_stack, left)
            # print(heights[left], len(left_stack))
            if len(left_stack) == 0:
                
                left_stack.append(left)
                left_res.append(-1)
            elif left < n and heights[left] < heights[left_stack[-1]]:
                while len(left_stack) > 0 and heights[left] <= heights[left_stack[-1]]:
                    left_stack.pop()
                if len(left_stack) == 0:
                    left_res.append(-1)
                else:
                    left_res.append(left_stack[-1])
                left_stack.append(left)
            else:
                left_res.append(left_stack[-1])
                left_stack.append(left)
            left += 1
            
                
        max_res = 0 
        right_res.reverse()

        for i in range(len(right_res)):
            max_res = max(max_res, heights[i] * (right_res[i] - left_res[i] - 1))
        
        return max_res
    
if __name__ == '__main__':
    solution = Solution()
    # heights = [2,1,5,6,2,3]
    heights = [2,4]

    print(solution.largestRectangleArea(heights))