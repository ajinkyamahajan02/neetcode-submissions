class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for element in nums:
            needed = abs(target - element)
            if needed in nums:
                return [nums.index(element), nums.index(needed)]