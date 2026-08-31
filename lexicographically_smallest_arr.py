from typing import List
class Solution:

    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:

        n = len(nums)
        arr = [[nums[i], i] for i in range(len(nums))]

        arr = sorted(arr, key = lambda a: a[0])
        ret = []
        i = 0
        while i < n:
            tmp = []
            start = i
            while i < n and (i == start or arr[i][0] - arr[i-1][0] <= limit):
                tmp.append(arr[i]) 
                i += 1
            
            sorted_indx = [tmp[k][1] for k in range(len(tmp))]
            sorted_indx = sorted(sorted_indx)
            # print(sorted_indx)
            for j in range(len(tmp)):
                ret.append([tmp[j][0], sorted_indx[j]])
            # print(ret)
            # i += 1

        ret = sorted(ret, key=lambda a: a[1])
        return [val[0] for val in ret]    

if __name__ == "__main__":
    s = Solution()
    nums = [1,5,3,9,8]
    limit = 2
    print(s.lexicographicallySmallestArray(nums=nums, limit=limit))