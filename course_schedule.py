from typing import List


# class Solution:
#     def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

#         deps = [[] for _ in range(numCourses)]

#         for pre in prerequisites:
#             deps[pre[1]].append(pre[0])
        
#         visited = [False for _ in range(numCourses)]
#         onPath = [False for _ in range(numCourses)]
#         flag = True
#         for cs in range(numCourses):
#             self.dfs(deps, onPath, cs, visited, flag)

#         return flag


    
#     def dfs(self, deps, onPath,  course, visited, flag):

#         if not flag:
#             return 
        
#         print(onPath)
#         print(onPath[course])
#         print(visited[course])

#         if onPath[course]:
#             flag = False
#             print(flag)
#             return 

#         if not visited[course]:
#             onPath[course] = True
#             visited[course] = True 
#             for c in deps[course]:
#                 self.dfs(deps, onPath, c, visited, flag)
#             onPath[course] = False

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        deps = {}
        count = [0 for _ in range(numCourses)]
        orders = []
        for pre_req in prerequisites:
            course_0, course_1 = pre_req
            deps[course_1] = deps.get(course_1, [])
            deps[course_1].append(course_0)
            count[course_0] += 1
        
        print(deps)
        queue = []
        for i in range(numCourses):
            if count[i] == 0:
                queue.append(i)
            
        while len(queue) > 0:
            course = queue.pop(0)
            orders.append(course)
            if deps.get(course):
                for c in deps.get(course):
                    count[c] -= 1 
                    if (count[c] == 0):
                        queue.append(c)
            

        return len(orders) == numCourses 


if __name__ == '__main__':
    solution = Solution()
    num_courses = 2
    pre_reqs = [[1, 0]]
    
    print(solution.canFinish(num_courses, pre_reqs))

        