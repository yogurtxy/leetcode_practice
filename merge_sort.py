from random import randint
from typing import List
import copy

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if (n <= 1):
            return nums 
        
        # return self.quick_sort(nums, 0, n-1)
        self.merge_sort(nums, 0, n-1)
        return nums    

    def merge_sort(self, nums, start, end):
        if start >= end:
            return 
        
        mid = start + (end - start) // 2 

        self.merge_sort(nums, start, mid)
        self.merge_sort(nums, mid+1, end)
        self.merge(nums, start, mid, mid+1, end)
        return 
    
    def merge(self, nums, l1, r1, l2, r2):
        # [1, 2, 5][1, 4, 8]
        # []
        sub_arr = copy.deepcopy(nums[l1: r1+1])
        l = len(sub_arr)
        k = 0
        pivot = l1

        while (l1 <= r1 and l2 <= r2):
            if sub_arr[l - 1 - (r1 - l1)] <= nums[l2]:
                nums[k+pivot] = sub_arr[l - 1-(r1-l1)]
                l1 += 1 
            else:
                nums[k+pivot] = nums[l2]
                l2 += 1
            k += 1
        
        while (l1 <= r1):
            nums[k+pivot] = sub_arr[l - 1 - (r1 - l1)]
            l1 += 1 
            k += 1
        while (l2 <= r2):
            nums[k+pivot] = nums[l2]
            l2 += 1
            k += 1


if __name__ == '__main__':
    solution = Solution()
    # s = "abcabcbb"
    nums = [5,1,1,2,0,0]
    print(solution.sortArray(nums))