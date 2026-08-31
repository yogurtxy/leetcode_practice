from typing import List
class Solution:
    def minLights(self, lights: List[int]) -> int:
        
        n = len(lights)
        cnts = [0 for _ in range(n)]

        for i in range(len(lights)):
            light = lights[i]
            if light > 0:    
                left = max(0, i - light)
                right = min(n-1, i + light)
                cnts[left] += 1
                if right + 1 < n:
                    cnts[right+1] -= 1
        
        for j in range(1, n):
            cnts[j] = cnts[j-1] + cnts[j]

        print(cnts)
        dark_num = 0
        ret = 0
        for i in range(n):
            if cnts[i] == 0:
                dark_num += 1
            else:
                ret += dark_num // 3 
                if dark_num % 3:
                    ret += 1
                dark_num = 0 
        ret += dark_num // 3
        if dark_num % 3:
            ret += 1
        return ret            
                

            
                
if __name__ == "__main__":
    s = Solution()
    lights = [1,0, 0]

    print(s.minLights(lights=lights))