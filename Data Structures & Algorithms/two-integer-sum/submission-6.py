class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        # have a key and value pair 
        for k,v in enumerate(nums):
            # check the diff
            diff = target  - v
            # if the diff in the map we return the index of the diff and the current index which is k
            if diff in map:
                return [map[diff],k]
            # else we add that number to the map
            map[v] = k
        # in case of none some might ask to return empty list
        return []


        map = {}
        for k,v in enumerate(nums):
            diff = target -v
            if diff in map:
                return [map[diff],k]
            map[v] = k
                