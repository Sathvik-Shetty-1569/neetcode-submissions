class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        dicts = {tuple(sorted(s)):s}
        dictt = {tuple(sorted(t)):s}

        if dicts == dictt:
            return True
        else:
            return False

