class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # 2 ways first is make a set then comapre the lens
        
        # 1. set - o(n) tc but in memory it rebuilds another set top to bottom
        """seen = set(nums)
        return True if len(seen)!= len(nums) else False"""
       

        # 2. use hash maps this way o(n) but if its finds the dup earlier it stops thus better space complexity o(n)

        map = set()
        for i in nums:
            if i in map:
                return True
            map.add(i)
        return False