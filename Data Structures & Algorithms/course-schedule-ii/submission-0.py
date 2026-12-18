class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        mapp = {i:[] for i in range(numCourses)}
        visited = set()
        path = []

        def dfs(curr):
            nonlocal path 

            if curr in visited:
                return False

            if curr in processed:
                return True 

            visited.add(curr)
            for needed in mapp[curr]:
                if not dfs(needed):
                    return False

            visited.remove(curr)
            processed.append(curr)
            path.append(curr)
            
            return True

        processed = set()
        for curr, needed in prerequisites:
            mapp[curr].append(needed)
            
        for course in range(numCourses):
            if not dfs(course):
                return []

        return path