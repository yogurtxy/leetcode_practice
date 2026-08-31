from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        if n == 1:
            return [1]
        
        prefix = [1 for _ in range(n)]
        suffix = [1 for _ in range(n)]
        print(n)

        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]

        for j in range(n-2, -1, -1):
    
            suffix[j] = suffix[j+1] * nums[j+1]
        
        ret = []
        for k in range(n):
            ret.append(prefix[k] * suffix[k])

        return ret

if __name__ == '__main__':
    solution = Solution()
    # s = "abcabcbb"
    nums = [1, 2, 3, 4]
    print(solution.productExceptSelf(nums))