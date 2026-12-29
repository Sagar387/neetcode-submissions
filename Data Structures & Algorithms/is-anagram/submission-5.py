class Solution:
    from collections import Counter

    def isAnagram(self, s: str, t: str) -> bool:
        # Uses o(n) TC and o(n) SC
        # s = s.lower().replace (" ", "") in case of like uppercase and spaces

       # or this straught up  print(Counter(s) == Counter(t))


        # base case if lens are not equal not anagram

        if len(t)!= len(s):
            return False
             
        # Set up on count map
        count = {}
        # loop over first to get the character and its freq
        for i in s:
            count[i] = count.get(i, 0) + 1
        # here we loop over second word and delete each time
        for y in t:
            count[y] = count.get(y,0) -1
        # if the values are all 0 then anaagram, else its not
        for n in count.values():
            if n!=0:
                return False
        return True

"""
        count_t = {}
        for x in t:
            count_t[x] = count_t.get(x,0)+1
        return count_t == count"""

