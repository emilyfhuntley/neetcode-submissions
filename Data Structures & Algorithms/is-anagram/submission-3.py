class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Brute force option is likely a two-pointer with O(n^2)

        # Think... how to make it better... 
        # Aim for: O(n + m) time and O(1) space
        # Maybe some kind of dict / hash table
        # For an anagram, the total occurences of each letter have to be the same and total length the same
        if len(s) != len(t):
            return False
            
        dict_s = dict()
        for char in s:
            if char in dict_s:
                dict_s[char] = dict_s[char] + 1
            else:
                dict_s[char] = 1
        
        for char in t:
            if char in dict_s:
                if dict_s[char] == 0:
                    return False
                dict_s[char] = dict_s[char] - 1
            else:
                return False
            

        
        return True