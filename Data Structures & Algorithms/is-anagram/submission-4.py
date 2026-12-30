# Using counter 
# Counter - collection which converts iterables like list or strings into dicts

from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)
    
