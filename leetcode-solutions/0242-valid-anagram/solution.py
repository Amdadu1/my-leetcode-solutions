class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        check_map ={}
        for char in s:
            check_map[char] = check_map.get(char, 0) + 1
        for char in t:
            value = check_map.get(char, 0)
            if value == 0:
                return False
            check_map[char] -= 1
        return True
