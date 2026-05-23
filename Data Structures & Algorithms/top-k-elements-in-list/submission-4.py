class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Given an integer array nums and an integer k
        # Return the k most frequent elements within the array

        # Max Heap Solution: O(nlogn) time, O(n) space
        
        # Get frequencies
        freqs = {}
        for num in nums:
            freqs[num] = 1 + freqs.get(num, 0)

        # Build max heap
        heap = []
        for num, freq in freqs.items():
            heapq.heappush_max(heap, (freq, num))
        
        # Return k items
        i = 0
        result = []
        while i < k:
            result.append(heapq.heappop_max(heap)[1])
            i += 1

        return result
