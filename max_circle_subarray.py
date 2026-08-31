from typing import List
class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        nums = nums * 2
        nums[0] = 0 
        dp = [0]
        ret = nums[1]
        print(nums)
        for i in range(1, len(nums)):
            dp.append(max(nums[i], dp[i-1] + nums[i]))
            print(i, max(nums[i], dp[i-1] + nums[i]))
            ret = max(dp[i], ret)
        return ret

if __name__ == "__main__":
    s = Solution()
    nums = [5,-3,5]
    print(s.maxSubarraySumCircular(nums=nums))