from typing import List

class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:

        envelopes = sorted(envelopes, key=lambda a: a[0])
        # dps = [1 for _ in range(len(envelopes))]
        dps = [1] * len(envelopes)
        ret = 0
        for i in range(1, len(envelopes)):
            for j in range(i):
                
                if (envelopes[i][0] > envelopes[j][0] and envelopes[i][1] > envelopes[j][1]):
                    dps[i] = max(dps[i], dps[j] + 1)
                    ret = max(ret, dps[i])
                    

        print(dps)
        return ret

if __name__ == '__main__':
    solution = Solution()
    envelopes = [[5,4],[6,4],[6,7],[2,3]]    
    print(solution.maxEnvelopes(envelopes))