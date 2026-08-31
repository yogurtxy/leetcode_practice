import heapq 
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        m = {}
        for num in nums:
            if num in m:
                m[num] += 1 
            else:
                m[num] = 1
        
        # pq = heapq.heapify([])
        pq = []

        for k, v in m.items():
            print(m, k, v)
            heapq.heappush(pq, [v, k])
        
        ret = []
        while len(pq) > 0:
            ret.append(heapq.heappop(pq)[1])
        ret.reverse()
        return ret[0:k]
if __name__ == '__main__':
    solution = Solution()
    s = "()"
    nums = [1,1,1,2,2,3]
    k = 2
    print(solution.topKFrequent(nums, k))