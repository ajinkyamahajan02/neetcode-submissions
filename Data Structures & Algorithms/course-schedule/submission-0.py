class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        courseMap = {i:[] for i in range(numCourses)}
        visitedSet = set()

        def dfs(curr):
            if courseMap[curr] == []:
                return True 

            if curr in visitedSet:
                return False

            visitedSet.add(curr)
            
            for needed in courseMap[curr]:
                if not dfs(needed):
                    return False
                courseMap[needed] = []
                visitedSet.remove(curr)
                return True

        for curr, needed in prerequisites:
            courseMap[curr].append(needed)

        for course in range(numCourses):
            if not dfs(course):
                return False
        return True 