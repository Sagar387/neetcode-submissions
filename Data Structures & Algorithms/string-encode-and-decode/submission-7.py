class Solution:

    def encode(self, strs: List[str]) -> str:
        # empty list for the encoding parts
        parts = []
        
        for s in strs:
            # we get the len of str have # then the str so we know
            parts.append(str(len(s))+ "#" + s)
        # since its append sperately we join it to be one
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result= []
        i = 0
        
        while i< len(s):
            j = i
            # i is set to start which is num, then # is j
            while s[j] != "#":
                j+=1
            # here 2#hi, i = 2 and j=# so the len is the slice betwen giving 2
            length = int(s[i:j])
            start = j+1
            # we get the start end of the len of char
            result.append(s[start: start+length])
            i = start + length
        return result
