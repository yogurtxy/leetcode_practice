
from typing import List
from random import randint

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if (n <= 1):
            return nums 
        
        return self.quick_sort(nums, 0, n)

    
    def quick_sort(self, nums, start, end):

        if start >= end -1:
            return 
   

        pivot = randint(start, end-1)
        pivot_num = nums[pivot]

        print(start, end, pivot)
        print(pivot_num)
        print(nums)

        left = start
        right = end - 1

        while left < right:
            while left <= right and nums[left] < pivot_num:
                left += 1 
            
            while right >= left and nums[right] > pivot_num:
                right -= 1 
            
            print(left, right)
            print(nums[left], nums[right], pivot_num)
            
            if (left < right):
                tmp = nums[left]
                nums[left] = nums[right] 
                nums[right] = tmp 

        self.quick_sort(nums, start, left)
        self.quick_sort(nums, left, end)
            
        return nums

if __name__ == '__main__':
    solution = Solution()
    # s = "abcabcbb"
    nums = [5,1,1,2,0,0]
    print(solution.sortArray(nums))