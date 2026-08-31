# class Solution:
#     def decodeString(self, s: str) -> str:
        
#         stack = []
#         n = len(s)
#         i = 0
#         ret = ""
#         while i < n:
#             j = i
#             if self.is_digit(s[i]):
#                 while j < n and self.is_digit(s[j]):
#                     j += 1 
#                 stack.append(s[i:j])
#                 i = j
#             elif self.is_alpha(s[i]):
#                 while j < n and self.is_alpha(s[j]):
#                     j += 1 
#                 stack.append(s[i:j])
#                 i = j 
#             elif s[i] == '[':
#                 stack.append(s[i:i+1])
#                 i += 1
#             else: 
#                 print(stack)
#                 sub_list = []
#                 while True:
#                     sub_s = stack.pop()
#                     if (sub_s == '['):
#                         break
#                     sub_list.append(sub_s)

#                 sub_list.reverse()
#                 l = int(stack.pop())
#                 cur_s = l * "".join(sub_list)
#                 stack.append(cur_s)
#                 i = i+1

#         for ss in stack:
#             ret += ss 
        
#         return ret
            
    
#     def is_digit(self, ch):
#         if ch >= '0' and ch <= '9':
#             return True 
#         return False 
    
#     def is_alpha(self, ch):
#         if ch >= 'a' and ch <= 'z':
#             return True 
        
#         return False

class Solution:
    def decodeString(self, s: str) -> str:
        tmp = []
        res = []

        n = len(s)
        right = n - 1 
        
        while right >= 0:
            if s[right] == ']':
                right -= 1
                if len(tmp) > 0:
                    res.append(''.join(tmp))
                    tmp = []
                continue 
            elif s[right] == '[':
                ss = ''.join(tmp)
                tmp = []
                tmp.append(ss)
                right -= 1
            elif s[right] >= 'a' and s[right] <= 'z':
                tmp.append(s[right])
                right -= 1
            else:
                cnt = []
                print(s[right], right)
                while right >= 0 and s[right] >= '0' and s[right] <= '9':
                    cnt.append(s[right])
                    right -= 1
                print(cnt, right)
                cnt.reverse()
                print(''.join(cnt))
                cnt = int(''.join(cnt))
                ss = ''.join(tmp)
                tmp = []
                tmp.append(ss*cnt)
            
        if len(tmp) > 0:
            res.extend(tmp)
        res.reverse()
        return ''.join(res)


if __name__ == '__main__':
    solution = Solution()
    # s = "3[a2[c]]"
    # s = "3[a]2[bc]"
    s = "2[abc]3[cd]ef"
    print(solution.decodeString(s))