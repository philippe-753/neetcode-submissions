from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq, t_freq = Counter(s), Counter(t)
        if len(s_freq) != len(t_freq):
            return False

        for char in s_freq:
            if s_freq[char] != t_freq[char]:
                return False
        
        return True



        