import math 

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        nums = []
        for x,y in points:
            dist = math.sqrt((x ** 2) + (y ** 2))
            nums.append([dist, x, y])

        heapq.heapify(nums)
        res = []
        while k > 0:
            dist, x, y = heapq.heappop(nums)
            res.append([x,y])
            k -= 1

        return res


