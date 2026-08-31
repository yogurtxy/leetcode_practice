from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        n = len(nums)
        for i in range(n):
            while (nums[i] <= n and nums[i] > 0 and nums[i] != i+1 and nums[i] != nums[nums[i]-1]):
                self.swap(nums, i, nums[i]-1)
        
        for j in range(n):
            if nums[j] != j + 1:
                return j+1
        
        return n+1

    
    def swap(self, nums, left, right):
        tmp = nums[left]
        nums[left] = nums[right]
        nums[right] = tmp 
        return

if __name__ == '__main__':
    solution = Solution()
    # s = "abcabcbb"
    nums = [1, 1]
    print(solution.firstMissingPositive(nums))