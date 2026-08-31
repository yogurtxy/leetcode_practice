from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        right = n - 1 
        res = []
        while right >= 0:
            # print(stack, right)
            if len(stack) == 0:
                # stack.append([temperatures[right], right])
                res.append(0)
            elif stack[-1][0] <= temperatures[right]:
                while len(stack) > 0 and stack[-1][0] <= temperatures[right]:
                    stack.pop()
                if len(stack) == 0:
                    res.append(0)
                else:
                    res.append(stack[-1][-1]-right)
                # stack.append([temperatures[right], right])
            else:
                res.append(stack[-1][-1]-right)
            stack.append([temperatures[right], right])
            right -= 1
        res.reverse()
        return res

if __name__ == "__main__":
    s = Solution()
    temperatures = [73,74,75,71,69,72,76,73]
    res = s.dailyTemperatures(temperatures=temperatures)
    print(res)
