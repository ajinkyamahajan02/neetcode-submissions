from collections import Counter 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_c = Counter()

        for element in nums:
            nums_c[element] = nums_c.get(element, 0) + 1

        return [item[0] for item in nums_c.most_common(k)]
