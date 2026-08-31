from typing import List

class Solution:
    def __init__(self):
        self.ret = []

    def pancakeSort(self, arr: List[int]) -> List[int]:

        sz = len(arr)
        self.pancake_sort(arr, sz)

        return self.ret

    
    def pancake_sort(self, arr, sz):
        if sz == 1:
            return
        max_idx = 0
        max_val = arr[0]
        for i in range(sz):
            if arr[i] > max_val:
                max_idx = i 
                max_val = arr[i]
        # print(max_idx)
           
        self.ret.append(max_idx+1)
        self.reverse(arr, max_idx+1)
        self.ret.append(sz)
        self.reverse(arr, sz)

        self.pancake_sort(arr, sz-1)
    
    def reverse(self, arr, idx):
        left = 0
        right = idx -1 
        while left < right:
            tmp = arr[right]
            arr[right] = arr[left] 
            arr[left] = tmp
            right -= 1
            left += 1

if __name__ == '__main__':
    solution = Solution()
    pancakes = [3,2,4,1]
    
    print(solution.pancakeSort(pancakes))