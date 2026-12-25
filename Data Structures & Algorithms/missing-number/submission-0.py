class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        total = 0;
        n = len(nums)
        for i in range(0,n+1):
            total += i 
        return total - sum(nums);
