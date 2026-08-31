import heapq 
from random import randint
from typing import List

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        # heapq.heapify_max(nums)
        # for i in range(k-1):
        #     heapq.heappop_max(nums)
        
        # return heapq.heappop_max(nums)
        n = len(nums)

        return self.quick_sort(nums, 0, n-1, n-k)


    def quick_sort(self, nums, start, end, k):

        if start == end:
            return nums[start]

        left = start
        right = end

        pivot = randint(left, right)
        pivot_num = nums[pivot]
        
        print(left, right, pivot, pivot_num)

        while left <= right:
            while (nums[left] < pivot_num):
                left += 1
            
            while (nums[right] > pivot_num):
                right -= 1
            
            if left <= right:
                tmp = nums[left]
                nums[left] = nums[right]
                nums[right] = tmp 
                left += 1 
                right -= 1 
        
        print(left, right, pivot, pivot_num)

        # if left - 1 == k:
        #     return pivot_num

        if left <= k:
            return self.quick_sort(nums, left, end, k)
        else:
            return self.quick_sort(nums, start, left-1, k) 
            

if __name__ == '__main__':
    solution = Solution()
    # s = "abcabcbb"
    nums = [3,2,3,1,2,4,5,5,6]
    k = 4
    print(solution.findKthLargest(nums, k))

                
