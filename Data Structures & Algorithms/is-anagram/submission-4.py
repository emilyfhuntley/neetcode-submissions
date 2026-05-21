class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Brute force option is likely a two-pointer with O(n^2)

        # Think... how to make it better... 
        # Aim for: O(n + m) time and O(1) space
        # Maybe some kind of dict / hash table
        # For an anagram, the total occurences of each letter have to be the same and total length the same
        # Check total length
        if len(s) != len(t):
            return False

        # Build two dicts
        dict_s, dict_t = {}, {}
        for i in range(len(s)):
            dict_s[s[i]] = 1 + dict_s.get(s[i], 0)
            dict_t[t[i]] = 1 + dict_t.get(t[i], 0) 

        # You can directly deep compare dictionaries!
        return dict_s == dict_t