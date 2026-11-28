from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        ad_list = dict()
        indegree = dict()
        for i in range(numCourses):
            ad_list[i] = list()
            indegree[i] = 0
        
        for course, pre in prerequisites:
            ad_list[pre].append(course)
            indegree[course] += 1
        
        queue = deque()
        for course, count in indegree.items():
            if count == 0:
                queue.append(course)
        if len(queue) == 0:
            return []
        
        res = list()
        while queue:
            course = queue.popleft()
            res.append(course)
            for nei in ad_list[course]:
                if indegree[nei] > 0:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)
        if len(res) < numCourses:
            return []
        else:
            return res


        