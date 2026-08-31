class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        ret = False
        m = {"(":")", "[": "]", "{": "}"}
        for ch in s:
            if ch in ('(', '[', '{'):
                stack.append(ch)
            elif ch in (')', ']', '}'):
                if stack and m[stack[-1]] == ch:
                    stack.pop()
                else:
                    return False
            else:
                return False
        if len(stack) > 0: return False
        else: return True
    
if __name__ == '__main__':
    solution = Solution()
    s = "()"

    print(solution.isValid(s))