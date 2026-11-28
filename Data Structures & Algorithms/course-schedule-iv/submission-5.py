from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        ad_list = dict()
        indegree = dict()
        prereqs = dict() # key: course, val: set of prereq courses for this course
        for i in range(numCourses):
            ad_list[i] = list()
            indegree[i] = 0
            prereqs[i] = set()
        for first, second in prerequisites:
            ad_list[first].append(second)
            indegree[second] += 1
        
        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        while queue:
            course = queue.popleft()
            for next_course in ad_list[course]:
                if indegree[next_course] > 0:
                    indegree[next_course] -= 1
                    prereqs[next_course].update(prereqs[course])
                    prereqs[next_course].add(course)
                    if indegree[next_course] == 0:
                        queue.append(next_course)
        res = list()
        for first, second in queries:
            if first in prereqs[second]:
                res.append(True)
            else:
                res.append(False)
        return res
            


        