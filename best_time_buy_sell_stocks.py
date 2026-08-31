import heapq 
from typing import List

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        min_val = prices[0]
        min_day = 0 
        days = len(prices)
        records = [0 for _ in range(days)]
        for i in range(days):
            if prices[i] < min_val:
                min_val = prices[i]
                min_day = i 
            else:
                records[min_day] = min(-1 * records[min_day], min_val - prices[i])
        print(records)
        heapq.heapify(records)
        ret = 0
        while k > 0:
            ret += heapq.heappop(records)
            k -= 1 
        return ret * -1
if __name__ == "__main__":
    s = Solution()
    k = 2
    prices = [3,2,6,5,0,3]
    print(s.maxProfit(k=k, prices=prices))