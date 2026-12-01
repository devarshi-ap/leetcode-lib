class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # check whether any contiguous substring of s2 with length len(s1) has the same character frequency map
        # make s1_dict (char-freq map)

        s1_dict = {}
        for c in s1:
            s1_dict[c] = s1_dict.get(c, 0) + 1
        
        # sliding window of length len(s1) over s2, each step check if window_dict == s1_dict
        l, r = 0, len(s1)-1
        while r < len(s2):
            window_dict = {}
            for c in s2[l:r+1]:
                window_dict[c] = window_dict.get(c, 0) + 1
            if s1_dict == window_dict:
                return True
            l += 1
            r += 1
        return False