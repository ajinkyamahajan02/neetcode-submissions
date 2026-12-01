from collections import Counter 

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnts = Counter(tasks)        
        heap = [-cnt for cnt in cnts.values()]
        heapq.heapify(heap)
        time = 0
        q = deque()

        while heap or q:
            time += 1

            if heap:
                temp = 1 + (heapq.heappop(heap))
                if temp:
                    q.append([temp, time+n])
            else:
                time = q[0][1]
            
            if q and q[0][1] == time:
                c = q.popleft()[0]
                heapq.heappush(heap, c)
        return time 



