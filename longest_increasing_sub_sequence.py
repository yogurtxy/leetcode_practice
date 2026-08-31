from typing import List

# class Solution:
#     def lengthOfLIS(self, nums: List[int]) -> int:
        
#         dp = [0 for _ in range(len(nums) + 1)]
#         s = []
#         ret = 0

#         for i in range(1, len(nums) + 1):
#             if len(s) == 0 or nums[i-1] > s[-1]:
#                 dp[i] = ret + 1
#                 s.append(nums[i-1])

#             else:
#                 while len(s) > 0 and s[-1] >= nums[i-1]:
#                     s.pop()
#                 s.append(nums[i-1])
#                 dp[i] = len(s)
#             print(dp)
#             print(s)
#             ret = max(dp[i], ret)
        
#         return ret
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        sub_arr = []
        dp = [1 for i in range(len(nums))]
        ret = 1
        for i in range(len(nums)):
            # for j in range(i):
            if len(sub_arr) == 0 or nums[i] > sub_arr[-1]:
                sub_arr.append(nums[i])
                dp[i] = len(sub_arr)
            else:
                idx = self.binary_search(sub_arr, nums[i])
                sub_arr[idx] = nums[i]
                dp[i] = idx + 1
            ret = max(ret, dp[i])
        
        return ret 
    
    def binary_search(self, arr, target):
        left = 0 
        right = len(arr) 
        # print(arr, target, left, right)
        while left < right:
            mid = (left + right) // 2
            # print(mid)
            # print(arr[mid], target)
            if (arr[mid] == target):
                return mid 
            elif (arr[mid] > target):
                right = mid
            else: 
                left = mid + 1 
        return left

if __name__ == '__main__':
    solution = Solution()

    # nums = [0,1,0,3,2,3]
    # nums = [10,9,2,5,3,7,101,18]
    nums = [7,7,7,7,7,7,7]


    print(solution.lengthOfLIS(nums))