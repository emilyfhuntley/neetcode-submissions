class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Given an array of strings strs, group all anagrams together into sublists.
        # You may return the output in any order.

        # Aim for: (m is the number of strings and n is the length of the longest string)
            # O(m * n) time
            # O(m) space

        # Thinking....
        # How would we group the strings before we even know they are anagrams? 
        #   Anagrams MUST be the same length, so we could group by length first?
        # How to avoid doing multiple nested loops in that scenario? 
        #   Group by length in hash map... then compare each length group to each other?
        # No... I don't like any of those... there's only 26 possible characters so lets do an array
        #   Build array for each string where we count occurence of each character
        #   Use the array as the key in the dictionary, and the value is a list of strings with that array

        # Groups dict: keys = counts array, values = list of anagrams
        groups = {}

        # Build array for each string where we cound occurence of each character
        for string in strs:
            counts = [0] * 26
            for char in string:
                counts[ord(char) - ord('a')] += 1
            groups.setdefault(tuple(counts), []).append(string)
        

        return list(groups.values())