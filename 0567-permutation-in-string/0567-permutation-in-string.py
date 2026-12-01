class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # check whether any contiguous substring of s2 with length len(s1) has the same character frequency map
        if len(s1) > len(s2):
            return False
        
        s1_dict = {}
        window_dict = {}
        
        # Build s1_dict and the initial window simultaneously
        for i in range(len(s1)):
            s1_dict[s1[i]] = s1_dict.get(s1[i], 0) + 1
            window_dict[s2[i]] = window_dict.get(s2[i], 0) + 1

        if s1_dict == window_dict:
            return True

        l, r = 0, len(s1)
        while r < len(s2):
            # Add new character entering from the right
            window_dict[s2[r]] = window_dict.get(s2[r], 0) + 1
            
            # Remove old character leaving from the left
            window_dict[s2[l]] -= 1
            if window_dict[s2[l]] == 0:
                del window_dict[s2[l]]
            l += 1
            r += 1

            if s1_dict == window_dict:
                return True

        return False
