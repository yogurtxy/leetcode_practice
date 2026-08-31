from typing import List

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        deps = {}
        counts = [0 for _ in range(numCourses)]
        for pre_req in prerequisites:
            a, b = pre_req
            if b not in deps:
                deps[b] = [a]
            else:
                deps[b].append(a)
            print(a, b, deps)
            counts[a] += 1
        print(deps)
        print(counts)
        
        queue = []
        
        for i in range(numCourses):
            if counts[i] == 0:
                queue.append(i)
        ret = []
        # {a: [b1, b2, b3], b: [c1, c2]}
        while len(queue) > 0:
            course = queue.pop(0)
            ret.append(course)
            if course in deps:
                for it in deps[course]:
                    counts[it] -= 1
                    if counts[it] == 0:
                        queue.append(it)
            
        if len(ret) == numCourses:
            return ret 
        else:
            return []
if __name__ == "__main__":
    s = Solution()
    numCourses = 4
    prerequisites = [[1,0],[2,0],[3,1],[3,2]]
    print(s.findOrder(numCourses=numCourses, prerequisites=prerequisites))