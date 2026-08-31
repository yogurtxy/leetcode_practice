from typing import List

class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)

        flag = False
        left = 0
        for i in range(1,n):
            if nums[n-i-1] < nums[n-i]:
                left = n-i-1
                flag = True
                break
        # print(left, flag)

        if not flag:
            nums.reverse()
        else:
            j = n - 1 
            while j >= 0 and nums[left]>=nums[j]:
                j -= 1 
            # print(left, j)

            nums[left], nums[j] = nums[j], nums[left]
            right = len(nums) - 1
            # left = left + 1
            # print(left, right)
            # print(nums)
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1


if __name__ == "__main__":
    s = Solution()
    nums = [1,2,3]
    s.nextPermutation(nums=nums)
    print(nums)