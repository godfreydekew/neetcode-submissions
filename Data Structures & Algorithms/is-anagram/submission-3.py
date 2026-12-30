class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        seen = []
        for c in s:  
            if c in seen:
                continue

            if (s.count(c) != t.count(c)):
                return False
            seen.append(c)

        return True
        