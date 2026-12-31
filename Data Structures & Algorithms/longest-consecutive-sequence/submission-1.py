class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0

        for num in nums_set:
            if (num - 1) not in nums_set:
                e = num
                sl = 0
                while e in nums_set:
                    sl += 1
                    e += 1

                longest = max(longest, sl)

        return longest
        