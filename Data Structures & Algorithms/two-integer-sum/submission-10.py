class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapp = {}
        i = 0
        for element in nums:
            mapp[element] = i
            i += 1

        for element, index in mapp.items():
            needed = abs(element - target)
            if needed in mapp.keys():
                return [mapp[element], mapp[needed]]