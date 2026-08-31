from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left = 0 
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2 
            print(left, right)
            if (nums[mid] == target):
                return mid
            elif (nums[mid] < target and nums[right] >= target): 
                left = mid + 1
            elif (nums[mid] < target and nums[left] >= target): 
                right = mid 
            elif (nums[mid] > target and nums[left] <= target):
                right = mid 
            elif (nums[mid] > target and nums[right] )
            else:
                left = mid + 1
        
        return -1 


if __name__ == '__main__':
    solution = Solution()

    # nums = [5,7,7,8,8,10]
    # nums = [4,5,6,7,0,1,2]
    # nums = [4,5,6,7,0,1,2]
    # nums = [5,1,3]
    nums = [5,1,2,3,4]

    target = 1
    print(solution.search(nums, target))
            