class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # best tc of o(n *k)
        # empty dict
        groups = {}
        # go over each word
        for w in strs:
            # make a counter for storing the number of letter in the word
            count = [0] * 26
            for ch in w:
                # this ajudsts to make it fit the 26 letter indedx thing
                count[ord(ch)- ord('a')] +=1
            key = tuple(count)
            # checks if the key not in groups we make first time 
            if key not in groups:
                groups[key] = []
            #else we append to that key the word, which must match
            groups[key].append(w)
        
        return list(groups.values())

        """
        could use this way with defualt dict method 
         res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values())"""