class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        new = set(nums)
        final = []

        for i in range(1, len(nums)+1):
            if i not in new:
                final.append(i)
            else :
                continue
        return final