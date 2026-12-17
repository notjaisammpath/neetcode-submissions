import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = defaultdict(int)
        for n in nums:
            map[n] += 1
        nums = []
        for key, v in map.items():
            heapq.heappush(nums, (v, key))
            if len(nums) > k:
                heapq.heappop(nums)
        return [x[1] for x in nums]
        
        
    
        