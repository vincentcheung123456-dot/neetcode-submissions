class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        check1, check2 = {}, {}
        for char in s:
            check1[char] = check1.get(char, 0) + 1
        for char in t:
            check2[char] = check2.get(char, 0) + 1
        return check1 == check2
