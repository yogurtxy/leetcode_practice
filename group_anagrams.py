from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        ret = {}
        for i in range(len(strs)):
            s = strs[i]
            count = [0] * 26
            for ch in s:
                count[ord(ch)-ord('a')] += 1
            # key = ''.join(list(map(str, count)))
            # print(count)
            if tuple(count) not in ret:
                ret[tuple(count)] = []
            ret[tuple(count)].append(s)
        result = []
        for k, v in ret.items():
            result.append(v)

        return result   
if __name__ == '__main__':
    solution = Solution()
    strs = ["bdddddddddd","bbbbbbbbbbc"]
    
    print(solution.groupAnagrams(strs))