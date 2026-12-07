class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen = {}
        for s_char in s:
            seen[s_char] = seen.get(s_char, 0) + 1
        
        for char in t:
            if char not in seen:
                return False

            seen[char] -= 1

            if seen[char] < 0:
                return False

                
        return True
        