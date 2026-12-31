class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n

        for i in range(1, n):
            result[i] = result[i-1] * nums[i-1]
            #print(i, result)

        pp = 1 #postfix_product
        for i in range(n-2, -1, -1):
            pp *= nums[i+1]
            result[i] *= pp
            #print(i, result)

        return result