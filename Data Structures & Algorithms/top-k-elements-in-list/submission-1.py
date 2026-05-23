class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Given an integer array nums and an integer k
        # Return the k most frequent elements within the array

        # Naiive Solution:

        # Create hash map
        counts = {}

        # Build a list of [frequency, number] pairs from the map. Key = num, value = freq
        for num in nums:
            counts[num] = 1 + counts.get(num, 0)

        # Sort this list in ascending order based on frequency.
        sorted = []
        for num, count in counts.items():
            sorted.append([count, num])
        sorted.sort()

        # Create an empty result list.
        result = []

        # Repeatedly pop from the end of the sorted list (highest frequency) and append the number to the result.
        for i in range(k):
            result.append(sorted.pop()[1])

        # Stop when the result contains k elements.
        # Return the result list.
        return result
