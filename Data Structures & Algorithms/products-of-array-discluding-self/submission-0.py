class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # make answer array
        answer = [1] * n
        left = 1
        # we make the left side list
        for i in range(n):
            answer[i] = left
            left *= nums[i]
        right = 1
        # here we make right side list going back
        for i in range(n-1,-1,-1):
            answer[i] *=right
            right *= nums[i]
        return answer        