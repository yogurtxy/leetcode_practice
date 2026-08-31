from typing import List

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        
        ret = []
        n = len(nums)
        left = self.binary_search_left(nums, 0, n-1, target)
        right = self.binary_search_right(nums, 0, n-1, target)
        ret.append(left)
        ret.append(right)
        return ret
    
    def binary_search_right(self, nums, left, right, target):
        
        while left <= right:
            print("right", left, right)
            mid = left + (right - left) // 2

            if nums[mid] == target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1 
        print("last right", left, right)
        # print(nums[left])
        if right < len(nums) and right >= 0 and nums[right]==target:
            return right
        return -1 
    
    def binary_search_left(self, nums, left, right, target):
        while left <= right:
            print("left", left, right)

            mid = left + (right - left) // 2
            if nums[mid] == target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid 
        print("last left", left, right)
        if left < len(nums) and left >= 0 and nums[left]==target:
            return left

        return -1


if __name__ == '__main__':
    solution = Solution()

    # nums = [5,7,7,8,8,10]
    nums = [2, 2]
    target = 8
    print(solution.searchRange(nums, target))