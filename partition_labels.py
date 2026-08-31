from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        m = {}
        for i in range(len(s)):
            m[s[i]] = i 
        print(m)
        end = 0 
        max_idx = 0 
        start = 0 
        ret = []
        for i in range(len(s)):
            max_idx = max(max_idx, m[s[i]])
            print(i, end, start, max_idx)
            if i == end:
                start = end
                end = max_idx
                if end != 0:
                    ret.append(end-start+1)
        
        return ret 

if __name__ == '__main__':
    solution = Solution()
    s = "ababcbacadefegdehijhklij"
    print(solution.partitionLabels(s))