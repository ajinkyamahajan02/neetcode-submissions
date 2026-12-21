class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapp = {}
        
        for i, n in enumerate(nums):
            mapp[n] = i

        for i, n in enumerate(nums):
            needed = target - n
            if needed in mapp and mapp[needed] != i:
                return [i, mapp[needed]]

        return []