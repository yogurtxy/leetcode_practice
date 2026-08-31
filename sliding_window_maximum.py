from typing import List
import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0 
        right = 0 
        sz = len(nums)
        pq = []
        heapq.heapify(pq)
        res = []

        while right < k:
            heapq.heappush(pq, [-1 * nums[right], right])
            right += 1
        
        while right <= sz:

            while True:
                item = heapq.heappop(pq)
                idx = item[1]
                cur_val = -1 * item[0]
                if idx >= left:
                    res.append(cur_val)
                    left += 1 
                    if idx >= left:
                        heapq.heappush(pq, [-1 * cur_val, idx])
                    if right < sz:
                        heapq.heappush(pq, [-1 * nums[right], right])
                    right += 1 
                    break
        
        return res



if __name__ == "__main__":
    s = Solution()
    nums = [1,3,-1,-3,5,3,6,7]
    k = 3
    print(s.maxSlidingWindow(nums=nums, k=k))
