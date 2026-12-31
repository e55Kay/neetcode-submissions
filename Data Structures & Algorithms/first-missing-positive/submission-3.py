class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        smallest = 1
        pf = 0
        for num in nums:
            if num > 0:
                pf = 1
                smallest = min(smallest, num)

        if pf == 0 or smallest != 1:
            return 1

        n = len(nums)
        flag = [0] * n

        for i in range(n):
            if nums[i] >= smallest and nums[i] <= n:
                flag[nums[i] - 1] = 1

            #print(i, flag)

        for i in range(n):
            if flag[i] == 0:
                return i + 1

        return n + 1
