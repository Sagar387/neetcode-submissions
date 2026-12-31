class Solution:
    from collections import Counter
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use counter to count the numbers and its freq
        count = Counter(nums)
        # set up bucket empty ones - 0 up to n empty list
        buckets = [[] for i in range(len(nums)+1)]
        
        # loop over to get the index being the freq and its number in the bucket 
        for num, c in count.items():
            buckets[c].append(num)
        result = []

        # now we need to go over the bucket in reverse, count down
        for c in range (len(nums), 0, -1):
            for num in buckets[c]:
                result.append(num)
                # only give k times
                if len(result)== k:
                    return result


        