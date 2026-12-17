class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        hi = 0
        for n in s:
            if n - 1 in s:
                continue
            c = 1
            while n + c in s:
                c += 1
            hi = max(c, hi)
        return hi
        