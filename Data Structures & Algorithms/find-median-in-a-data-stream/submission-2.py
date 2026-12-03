class MedianFinder:

    def __init__(self):
        self.smallPart = []
        self.bigPart = []
        heapq.heapify(self.smallPart)
        heapq.heapify(self.bigPart)
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.smallPart, -1 * num)
        
        if len(self.smallPart) > len(self.bigPart) + 1:
            val = heapq.heappop(self.smallPart) 
            heapq.heappush(self.bigPart, (-1 * val))

        if len(self.smallPart) + 1 < len(self.bigPart):
            val = heapq.heappop(self.bigPart)
            heapq.heappush(self.smallPart, -1 * val)
            
        if self.smallPart and self.bigPart and (-1 * self.smallPart[0]) > self.bigPart[0]:
            val1 = heapq.heappop(self.smallPart)
            heapq.heappush(self.bigPart, (-1 * val1))
            val2 = heapq.heappop(self.bigPart)
            heapq.heappush(self.bigPart, (val2))

    def findMedian(self) -> float:
        if len(self.smallPart) > len(self.bigPart):
            return float(-1 * self.smallPart[0])
        elif len(self.smallPart) < len(self.bigPart):
            return float(self.bigPart[0])

        return float(((-1 * self.smallPart[0]) + self.bigPart[0]) / 2)
        
        