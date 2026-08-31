from typing import List
class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if nums[0] < nums[-1]:
            return nums[0]
        
        left = 0 
        right = n 

        while left < right:
            mid = (left + right) // 2 
            print(left, right, mid)
            if nums[mid] < nums[mid-1]:
                return nums[mid]
            elif nums[mid] <= nums[right-1]:
                right = mid 
            else:
                left = mid + 1
        
        print(left, right)
        return nums[left-1]

if __name__ == "__main__":
    s = Solution()
    nums = [3,4,5,1,2]
    print(s.findMin(nums=nums))